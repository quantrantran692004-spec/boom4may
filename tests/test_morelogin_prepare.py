import socket
import threading
import unittest
import queue
from types import SimpleNamespace
from unittest.mock import Mock, patch

from amazon_android.core import AMAZON_PACKAGE
from amazon_android.desktop import Window
from amazon_android.runner import RunJob, AccountData
from amazon_android.random_prefix import build_random_steps
from amazon_android.settings import AppSettings
from morelogin_cloud.cloud import MoreLoginError
from morelogin_cloud.create import CreateState
from morelogin_cloud.prepare import LocalAdbBridge, connect_adb, ensure_amazon_installed, prepare_amazon, _grant_amazon_notifications, _ssh_details


class MoreLoginPrepareTests(unittest.TestCase):
    def test_installed_amazon_is_not_installed_again(self):
        state = CreateState()
        with patch('morelogin_cloud.prepare._post', return_value=[{'packageName': AMAZON_PACKAGE}]) as post:
            ensure_amazon_installed('11', state, '', threading.Event())
        self.assertEqual(post.call_count, 1)
        self.assertEqual(post.call_args.args[0], '/api/cloudphone/app/installedList')
        self.assertFalse(state.install_sent)

    def test_catalog_selects_exact_shopping_package_then_waits_for_install(self):
        state = CreateState()
        data = {'dataList': [{'packageName': 'com.amazon.flex.rabbit', 'appVersionList': [{'id': 'bad'}]},
                             {'packageName': AMAZON_PACKAGE, 'appVersionList': [{'id': 'shopping-version'}]}]}
        with patch('morelogin_cloud.prepare._post', side_effect=[[], data, True, [{'packageName': AMAZON_PACKAGE}]]) as post:
            ensure_amazon_installed('11', state, '', threading.Event())
        self.assertEqual(post.call_args_list[2].args[:2], ('/api/cloudphone/app/install',
                         {'id': '11', 'appVersionId': 'shopping-version'}))
        self.assertTrue(state.install_sent)

    def test_existing_install_request_is_not_repeated(self):
        state = CreateState(install_sent=True)
        stop = Mock(is_set=Mock(side_effect=[False, True]))
        with patch('morelogin_cloud.prepare._post', return_value=[]) as post:
            with self.assertRaises(MoreLoginError):
                ensure_amazon_installed('11', state, '', stop)
        self.assertTrue(all(c.args[0] != '/api/cloudphone/app/install' for c in post.call_args_list))

    def test_direct_adb_authenticates_and_binds_exact_phone(self):
        state = CreateState()
        bridge = Mock(serial='127.0.0.1:40001')
        info = {'id': '11', 'adbIp': '203.0.113.4', 'adbPort': '5555', 'adbPassword': 'samplecode', 'command': None}
        replies = [{'pages': '1', 'dataList': [{'id': '11', 'envStatus': 4, 'supportAdb': True, 'enableAdb': True}]}, [info]]
        output = [SimpleNamespace(returncode=0, stdout='connected to endpoint', stderr=''),
                  SimpleNamespace(returncode=0, stdout='OK', stderr=''),
                  SimpleNamespace(returncode=0, stdout='15\n', stderr='')]
        with patch('morelogin_cloud.prepare._post', side_effect=replies), \
             patch('morelogin_cloud.prepare.LocalAdbBridge', return_value=bridge) as factory, \
             patch('morelogin_cloud.prepare._adb_command', side_effect=output) as adb:
            phone = connect_adb('11', state, '', threading.Event())
        factory.assert_called_once_with('203.0.113.4', 5555)
        self.assertEqual(phone.serial, '127.0.0.1:40001')
        self.assertIs(state.bridge, bridge)
        self.assertEqual(adb.call_args_list[1].args, ('-s', '127.0.0.1:40001', 'shell', 'samplecode'))

    def test_ssh_adb_connects_and_verifies_without_sending_password_to_shell(self):
        state = CreateState()
        row = {'id': '11', 'envStatus': 4, 'supportAdb': True, 'enableAdb': True}
        command = 'ssh -oStrictHostKeyChecking=accept-new s@203.0.113.4 -p 1824 -L 5555:localhost:1 -Nf'
        info = {'id': '11', 'adbIp': 'localhost', 'adbPort': '5555', 'adbPassword': 'samplecode', 'command': command}
        bridge = Mock(serial='127.0.0.1:40001')
        outputs = [SimpleNamespace(returncode=0, stdout='connected to endpoint', stderr=''),
                   SimpleNamespace(returncode=0, stdout='15', stderr='')]
        with patch('morelogin_cloud.prepare._post', side_effect=[{'pages': '1', 'dataList': [row]}, [info]]), \
             patch('morelogin_cloud.prepare.SshAdbBridge', return_value=bridge) as factory, \
             patch('morelogin_cloud.prepare._adb_command', side_effect=outputs) as adb:
            self.assertEqual(connect_adb('11', state, '', threading.Event()).serial, bridge.serial)
        factory.assert_called_once_with(command, 'samplecode')
        self.assertEqual(adb.call_args_list[1].args, ('-s', bridge.serial, 'shell', 'getprop', 'ro.build.version.release'))
        self.assertIs(state.bridge, bridge)

    def test_ssh_command_parser_rejects_arbitrary_commands(self):
        command = 'ssh -oStrictHostKeyChecking=accept-new s@203.0.113.4 -p 1824 -L 5555:localhost:1 -Nf'
        self.assertEqual(_ssh_details(command), ('s', '203.0.113.4', 1824, 1))
        for invalid in (command + ' evil', command + ' -oProxyCommand=bad',
                        command.replace('localhost:1', 'example.com:1')):
            with self.assertRaises(MoreLoginError):
                _ssh_details(invalid)

    def test_adb_retries_temporary_connect_failure_for_same_phone(self):
        state = CreateState()
        bridge = Mock(serial='127.0.0.1:40001')
        row = {'id': '11', 'envStatus': 4, 'supportAdb': True, 'enableAdb': True}
        info = {'id': '11', 'adbIp': '203.0.113.4', 'adbPort': '5555', 'adbPassword': 'samplecode'}
        outputs = [SimpleNamespace(returncode=1, stdout='failed', stderr=''),
                   SimpleNamespace(returncode=0, stdout='connected to endpoint', stderr=''),
                   SimpleNamespace(returncode=0, stdout='OK', stderr=''),
                   SimpleNamespace(returncode=0, stdout='15', stderr='')]
        stop = Mock(is_set=Mock(return_value=False))
        with patch('morelogin_cloud.prepare._post', side_effect=[{'pages': '1', 'dataList': [row]}, [info]]), \
             patch('morelogin_cloud.prepare.LocalAdbBridge', return_value=bridge), \
             patch('morelogin_cloud.prepare._adb_command', side_effect=outputs) as adb:
            self.assertEqual(connect_adb('11', state, '', stop).serial, bridge.serial)
        self.assertEqual(adb.call_args_list[0].args, ('connect', bridge.serial))
        self.assertEqual(adb.call_args_list[1].args, ('connect', bridge.serial))

    def test_local_relay_forwards_bytes_without_mixup(self):
        server = socket.socket()
        server.bind(('127.0.0.1', 0))
        server.listen(1)
        port = server.getsockname()[1]
        def echo():
            with server:
                client, _ = server.accept()
                with client:
                    client.sendall(client.recv(32))
        thread = threading.Thread(target=echo, daemon=True)
        thread.start()
        bridge = LocalAdbBridge('127.0.0.1', port)
        try:
            with socket.create_connection(('127.0.0.1', int(bridge.serial.split(':')[1])), timeout=3) as client:
                client.sendall(b'phone-one')
                self.assertEqual(client.recv(32), b'phone-one')
        finally:
            bridge.close()
        thread.join(3)

    def test_prepares_app_then_opens_shared_amazon_menu(self):
        state = CreateState()
        phone = SimpleNamespace(serial='127.0.0.1:40001')
        with patch('morelogin_cloud.prepare.ensure_amazon_installed') as install, \
             patch('morelogin_cloud.prepare.connect_adb', return_value=phone), \
             patch('morelogin_cloud.prepare._grant_amazon_notifications', return_value=True) as grant, \
             patch('morelogin_cloud.prepare.amazon_is_foreground', return_value=True), \
             patch('morelogin_cloud.prepare.open_home_menu', return_value={'stage': 'HOME_MENU_OPEN'}) as menu:
            result = prepare_amazon('11', state, '', threading.Event())
        self.assertEqual(result, phone.serial)
        install.assert_called_once()
        grant.assert_called_once()
        menu.assert_called_once()
        self.assertTrue(state.menu_ready)

    def test_notification_dialog_is_handled_before_foreground_wait_finishes(self):
        state = CreateState()
        phone = SimpleNamespace(serial='127.0.0.1:40001')
        button = {'text': 'ALLOW'}
        with patch('morelogin_cloud.prepare.ensure_amazon_installed'), \
             patch('morelogin_cloud.prepare.connect_adb', return_value=phone), \
             patch('morelogin_cloud.prepare._grant_amazon_notifications', return_value=False), \
             patch('morelogin_cloud.prepare.amazon_is_foreground', side_effect=[False, True]), \
             patch('morelogin_cloud.prepare._post'), \
             patch('morelogin_cloud.prepare._nodes', side_effect=[[button], []]), \
             patch('morelogin_cloud.prepare._notification_allow_button', side_effect=[button, None]), \
             patch('morelogin_cloud.prepare._tap') as tap, \
             patch('morelogin_cloud.prepare.open_home_menu', return_value={'stage': 'HOME_MENU_OPEN'}):
            stop = Mock(is_set=Mock(return_value=False))
            self.assertEqual(prepare_amazon('11', state, '', stop), phone.serial)
        tap.assert_called_once_with(phone, button)

    def test_notification_grant_targets_only_amazon_on_the_bound_phone(self):
        phone = SimpleNamespace(serial='127.0.0.1:40001')
        good = SimpleNamespace(returncode=0, stdout='', stderr='')
        with patch('morelogin_cloud.prepare.cloud_adb', return_value=good) as adb:
            self.assertTrue(_grant_amazon_notifications(phone, threading.Event()))
        adb.assert_called_once_with(phone, 'shell', 'pm', 'grant', AMAZON_PACKAGE,
                                    'android.permission.POST_NOTIFICATIONS', timeout=6, check=False)

    def test_notification_grant_rejection_keeps_fallback_available(self):
        phone = SimpleNamespace(serial='127.0.0.1:40001')
        failure = SimpleNamespace(returncode=0, stdout='SecurityException', stderr='')
        with patch('morelogin_cloud.prepare.cloud_adb', return_value=failure):
            self.assertFalse(_grant_amazon_notifications(phone, threading.Event()))

    def test_notification_grant_is_sent_before_amazon_is_opened(self):
        state = CreateState()
        phone = SimpleNamespace(serial='127.0.0.1:40001')
        events = []
        with patch('morelogin_cloud.prepare.ensure_amazon_installed'), \
             patch('morelogin_cloud.prepare.connect_adb', return_value=phone), \
             patch('morelogin_cloud.prepare._grant_amazon_notifications', side_effect=lambda *_: events.append('grant')), \
             patch('morelogin_cloud.prepare.amazon_is_foreground', side_effect=[False, True]), \
             patch('morelogin_cloud.prepare._post', side_effect=lambda *_: events.append('launch')), \
             patch('morelogin_cloud.prepare._nodes', return_value=[]), \
             patch('morelogin_cloud.prepare.open_home_menu', return_value={'stage': 'HOME_MENU_OPEN'}):
            prepare_amazon('11', state, '', threading.Event())
        self.assertEqual(events, ['grant', 'launch'])

    def test_resume_reconnects_adb_without_reopening_the_menu(self):
        state = CreateState(phone_id='11', complete=True, menu_ready=True)
        job = RunJob(0, 'batch', None)
        coordinator = Mock()
        output = queue.Queue()
        busy = threading.Event()
        busy.set()
        serials, opened = {}, {}
        with patch('amazon_android.desktop.create_cloud_phone'), \
             patch('amazon_android.desktop.show_phone_window_async'), \
             patch('amazon_android.desktop.connect_adb', return_value=SimpleNamespace(serial='127.0.0.1:40002')) as connect, \
             patch('amazon_android.desktop.prepare_amazon') as prepare:
            Window._run_morelogin_phone(job, 'q1', state, coordinator, '', output,
                threading.Event(), threading.Event(), busy, set(), serials, opened)
        connect.assert_called_once()
        prepare.assert_not_called()
        self.assertEqual(serials[0], '127.0.0.1:40002')
        self.assertEqual(output.get_nowait()[2], 'morelogin_resume_ready')

    def test_worker_opens_window_watcher_during_start_without_waiting_for_running(self):
        state = CreateState(phone_id='11', complete=True, menu_ready=True)
        job = RunJob(0, 'batch', None)
        events = []
        coordinator = Mock()
        def start(_index, _name, _stop, _progress, *, on_open):
            events.append('starting')
            on_open()
            events.append('running')
        coordinator.start.side_effect = start
        with patch('amazon_android.desktop.create_cloud_phone'), \
             patch('amazon_android.desktop.show_phone_window_async', side_effect=lambda *_: events.append('watch')), \
             patch('amazon_android.desktop.connect_adb', return_value=SimpleNamespace(serial='127.0.0.1:40002')):
            Window._run_morelogin_phone(job, 'q1', state, coordinator, '', queue.Queue(),
                threading.Event(), threading.Event(), threading.Event(), set(), {}, {})
        self.assertEqual(events, ['starting', 'watch', 'running'])

    def test_paused_shared_flow_reconnects_before_continuing(self):
        window = Window.__new__(Window)
        window.settings = SimpleNamespace(morelogin_enabled=True)
        window.post_menu_sessions = {0: SimpleNamespace(state='PAUSED')}
        window.post_menu_workers = {}
        window._edited_locked_rows = set()
        window.running = True
        window._start_morelogin_manual = Mock()
        window._continue_profile(0)
        window._start_morelogin_manual.assert_called_once_with(0)

    def test_reg_handoff_builds_shared_full_steps_and_separate_machine_state(self):
        window = Window.__new__(Window)
        settings = AppSettings(account_flow_mode='create', morelogin_enabled=True, two_fa_enabled=True)
        window.settings = settings
        window.registry = None
        accounts = [AccountData('+12025550101', 'First Example', 'pass1', 'https://example.com/one'),
                    AccountData('+12025550102', 'Second Example', 'pass2', 'https://example.com/two')]
        window.jobs = {i: RunJob(i, 'batch', None, account=accounts[i]) for i in range(2)}
        window.post_menu_sessions, window.post_menu_steps, window.post_menu_workers = {}, {}, {}
        window.post_menu_stops, window.phone_stop_after_step = {}, {}
        window.post_menu_resume_after_stop = set()
        window.post_menu_step_factories = {0: build_random_steps, 1: build_random_steps}
        window.morelogin_flow_settings = {0: settings, 1: settings}
        window.phone_serials = {0: '127.0.0.1:49001', 1: '127.0.0.1:49002'}
        window.menu_opened_at = {}
        window.cancel = threading.Event()
        window.events, window.otp_events, window.otp_status_events = queue.Queue(), queue.Queue(), queue.Queue()
        window.values = [{'profile_name': Mock(get=Mock(return_value=f'q{i+1}'))} for i in range(2)]
        with patch('amazon_android.desktop.threading.Thread') as workers:
            window._start_post_menu(0)
            window._start_post_menu(1)
        steps1 = [step.name for step in window.post_menu_steps[0]]
        steps2 = [step.name for step in window.post_menu_steps[1]]
        self.assertEqual(steps1, steps2)
        for expected in ('b1 ', 'b6 ', 'b9 ', 'b11b ', 'b39 ', '2FA 01', '2FA 19'):
            self.assertTrue(any(name.startswith(expected) for name in steps1), expected)
        self.assertIsNot(window.post_menu_sessions[0].registration, window.post_menu_sessions[1].registration)
        self.assertEqual(window.post_menu_sessions[0].bound_serial, window.phone_serials[0])
        self.assertEqual(window.post_menu_sessions[1].bound_serial, window.phone_serials[1])
        self.assertIs(window.jobs[0].account, accounts[0])
        self.assertIs(window.jobs[1].account, accounts[1])
        self.assertEqual(workers.call_count, 2)
