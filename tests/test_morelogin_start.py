import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from morelogin_cloud.cloud import MoreLoginError, Phone
from morelogin_cloud.create import CreateState
from morelogin_cloud.start import StartCoordinator
from amazon_android.desktop import Window


def ready(phone_id):
    return CreateState(complete=True, phone_id=phone_id, renamed=True)


class MoreLoginStartTests(unittest.TestCase):
    def test_continue_for_stopping_phone_queues_then_runs_manual(self):
        window = Window.__new__(Window)
        window.settings = SimpleNamespace(morelogin_enabled=True)
        window.morelogin_create_states = {0: ready('11')}
        busy = threading.Event()
        busy.set()
        phone_stop = threading.Event()
        phone_stop.set()
        window.morelogin_busy = {0: busy}
        window.phone_stop_after_step = {0: phone_stop}
        window.morelogin_resume_after_stop = set()
        window.status = [('', 'stop_requested')]
        window.running = True
        window._refresh_devices = Mock()
        window._start_morelogin_manual = Mock()
        window._continue_profile(0)
        self.assertIn(0, window.morelogin_resume_after_stop)
        window._start_morelogin_manual.assert_not_called()
        busy.clear()
        window._continue_profile(0)
        window._start_morelogin_manual.assert_called_once_with(0)

    def test_start_offline_phone_once_then_wait_until_running(self):
        state = ready('11')
        gate = StartCoordinator({0: state}, 1, '')
        gate.register([0])
        reads = [[Phone('11', 'q1', 2)], [Phone('11', 'q1', 3)], [Phone('11', 'q1', 4)]]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('morelogin_cloud.start.list_cloud_phones', side_effect=reads), \
             patch('morelogin_cloud.start._post') as post:
            gate.start(0, 'q1', stop)
        post.assert_called_once_with('/api/cloudphone/powerOn', {'id': '11', 'headless': False}, '')
        self.assertTrue(state.start_confirmed)

    def test_window_watcher_starts_before_power_on_returns(self):
        state = ready('11')
        gate = StartCoordinator({0: state}, 1, '')
        gate.register([0])
        reads = [[Phone('11', 'q1', 2)], [Phone('11', 'q1', 4)]]
        events = []
        with patch('morelogin_cloud.start.list_cloud_phones', side_effect=reads), \
             patch('morelogin_cloud.start._post', side_effect=lambda *_: events.append('power_on')):
            gate.start(0, 'q1', threading.Event(), on_open=lambda: events.append('watch'))
        self.assertEqual(events, ['watch', 'power_on'])

    def test_already_starting_or_running_starts_watcher_once_without_power_on(self):
        for status in (3, 4):
            with self.subTest(status=status):
                state = ready('11')
                gate = StartCoordinator({0: state}, 1, '')
                gate.register([0])
                reads = [[Phone('11', 'q1', status)], [Phone('11', 'q1', 4)]]
                watcher = Mock()
                with patch('morelogin_cloud.start.list_cloud_phones', side_effect=reads), \
                     patch('morelogin_cloud.start._post') as post:
                    gate.start(0, 'q1', threading.Event(), on_open=watcher)
                watcher.assert_called_once()
                post.assert_not_called()

    def test_queued_phone_waits_for_slot_before_starting_window_watcher(self):
        first, second = ready('11'), ready('22')
        first.start_sent = first.start_confirmed = True
        gate = StartCoordinator({0: first, 1: second}, 1, '')
        gate.register([0, 1])
        reads = [[Phone('11', 'q1', 4), Phone('22', 'q2', 2)],
                 [Phone('11', 'q1', 2), Phone('22', 'q2', 2)],
                 [Phone('11', 'q1', 2), Phone('22', 'q2', 4)]]
        events = []
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(side_effect=lambda _: events.append('wait')))
        with patch('morelogin_cloud.start.list_cloud_phones', side_effect=reads), \
             patch('morelogin_cloud.start._post', side_effect=lambda *_: events.append('start')):
            gate.start(1, 'q2', stop, on_open=lambda: events.append('watch'))
        self.assertEqual(events, ['wait', 'watch', 'start'])

    def test_stop_while_starting_watcher_does_not_send_start(self):
        state = ready('11')
        gate = StartCoordinator({0: state}, 1, '')
        gate.register([0])
        stop = threading.Event()
        with patch('morelogin_cloud.start.list_cloud_phones', return_value=[Phone('11', 'q1', 2)]), \
             patch('morelogin_cloud.start._post') as post:
            with self.assertRaises(MoreLoginError):
                gate.start(0, 'q1', stop, on_open=stop.set)
        self.assertFalse(state.start_sent)
        post.assert_not_called()

    def test_running_phone_is_not_started_again(self):
        state = ready('11')
        gate = StartCoordinator({0: state}, 1, '')
        gate.register([0])
        with patch('morelogin_cloud.start.list_cloud_phones', return_value=[Phone('11', 'q1', 4)]), \
             patch('morelogin_cloud.start._post') as post:
            gate.start(0, 'q1', threading.Event())
        post.assert_not_called()
        self.assertTrue(state.start_confirmed)

    def test_start_timeout_is_not_resent_while_offline(self):
        state = ready('11')
        gate = StartCoordinator({0: state}, 1, '')
        gate.register([0])
        with patch('morelogin_cloud.start.list_cloud_phones', return_value=[Phone('11', 'q1', 2)]), \
             patch('morelogin_cloud.start._post', side_effect=MoreLoginError('timeout')) as post:
            for _ in range(2):
                with self.assertRaises(MoreLoginError):
                    gate.start(0, 'q1', threading.Event())
        post.assert_called_once()

    def test_waits_for_other_automatic_phone_to_be_turned_off(self):
        first, second = ready('11'), ready('22')
        first.start_sent = first.start_confirmed = True
        gate = StartCoordinator({0: first, 1: second}, 1, '')
        gate.register([0, 1])
        reads = [[Phone('11', 'q1', 4), Phone('22', 'q2', 2)],
                 [Phone('11', 'q1', 2), Phone('22', 'q2', 2)],
                 [Phone('11', 'q1', 2), Phone('22', 'q2', 4)]]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('morelogin_cloud.start.list_cloud_phones', side_effect=reads), \
             patch('morelogin_cloud.start._post') as post:
            gate.start(1, 'q2', stop)
        self.assertEqual(stop.wait.call_args_list[0].args[0], 2)
        post.assert_called_once_with('/api/cloudphone/powerOn', {'id': '22', 'headless': False}, '')
        self.assertTrue(second.start_confirmed)

    def test_manual_continue_does_not_occupy_automatic_slot(self):
        first, second = ready('11'), ready('22')
        first.start_sent = first.start_confirmed = True
        gate = StartCoordinator({0: first, 1: second}, 1, '')
        gate.register([0])
        gate.register([1], manual=True)
        reads = [[Phone('11', 'q1', 4), Phone('22', 'q2', 2)],
                 [Phone('11', 'q1', 4), Phone('22', 'q2', 4)]]
        with patch('morelogin_cloud.start.list_cloud_phones', side_effect=reads), \
             patch('morelogin_cloud.start._post') as post:
            gate.start(1, 'q2', threading.Event())
        post.assert_called_once()
        self.assertNotIn(1, gate.automatic)

    def test_existing_running_profile_counts_before_its_worker_has_loaded_id(self):
        first, second = ready(''), ready('22')
        gate = StartCoordinator({0: first, 1: second}, 1, '')
        gate.register([0, 1], names={0: 'q1', 1: 'q2'})
        reads = [[Phone('11', 'q1', 4), Phone('22', 'q2', 2)],
                 [Phone('11', 'q1', 2), Phone('22', 'q2', 2)],
                 [Phone('11', 'q1', 2), Phone('22', 'q2', 4)]]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('morelogin_cloud.start.list_cloud_phones', side_effect=reads), \
             patch('morelogin_cloud.start._post') as post:
            gate.start(1, 'q2', stop)
        self.assertEqual(stop.wait.call_args_list[0].args[0], 2)
        post.assert_called_once()
