import sys
import time
import unittest
from unittest.mock import patch

import customtkinter as ctk

from amazon_android import desktop
from amazon_android.settings import AppSettings
from morelogin_cloud.cloud import Phone
from amazon_android.runner import AccountData, RunJob
from amazon_android.post_menu import PostMenuStep


@unittest.skipUnless(sys.platform == 'win32', 'Tk window test requires Windows')
class MoreLoginIntegrationTests(unittest.TestCase):
    def test_switch_connects_in_existing_tool_and_does_not_run_swarmote(self):
        class HiddenRoot(ctk.CTk):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.withdraw()

        class HiddenDialog(ctk.CTkToplevel):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.withdraw()

        def descendants(widget):
            for child in widget.winfo_children():
                yield child
                yield from descendants(child)

        with patch.object(desktop.ctk, 'CTk', HiddenRoot), \
             patch.object(desktop.ctk, 'CTkToplevel', HiddenDialog), \
             patch.object(desktop, 'load_settings', return_value=AppSettings()), \
             patch.object(desktop, 'save_settings'), \
             patch.object(desktop, 'list_cloud_phones', return_value=[Phone('id1', 'cloud-q1', 4)]), \
             patch.object(desktop, 'run_batch') as run_batch:
            window = desktop.Window()
            try:
                window._open_settings()
                controls = list(descendants(window.settings_window))
                switch = next(x for x in controls if isinstance(x, ctk.CTkSwitch)
                              and x.cget('text') == 'MoreLogin Cloud Phone')
                switch.toggle()
                next(x for x in controls if isinstance(x, ctk.CTkButton)
                     and x.cget('text') == 'Lưu Settings').invoke()
                end = time.monotonic() + 5
                while time.monotonic() < end and not window.morelogin_phones:
                    window.root.update()
                    time.sleep(.05)
                self.assertTrue(window.settings.morelogin_enabled)
                self.assertEqual(window.platform_label.cget('text'), 'MoreLogin')
                self.assertEqual(window.morelogin_phones[0].id, 'id1')
                self.assertIn('cloud-q1', window.morelogin_status.cget('text'))
                self.assertTrue(window.morelogin_panel.winfo_manager())
                with patch.object(desktop.messagebox, 'showerror'):
                    window._start()
                window._continue_profile(0)
                window._attach_from_menu()
                with patch.object(desktop.messagebox, 'showerror'):
                    window._launch([0])
                run_batch.assert_not_called()
                self.assertIn('chờ hướng dẫn', window.run_note.cget('text'))
                window.jobs[0] = object()
                window._open_settings()
                controls = list(descendants(window.settings_window))
                switch = next(x for x in controls if isinstance(x, ctk.CTkSwitch)
                              and x.cget('text') == 'MoreLogin Cloud Phone')
                switch.toggle()
                with patch.object(desktop.messagebox, 'showerror') as error:
                    next(x for x in controls if isinstance(x, ctk.CTkButton)
                         and x.cget('text') == 'Lưu Settings').invoke()
                error.assert_called_once()
                self.assertTrue(window.settings.morelogin_enabled)
                self.assertIn(0, window.jobs)
                window.settings_window.destroy()
            finally:
                for callback in window.root.tk.call('after', 'info'):
                    window.root.after_cancel(callback)
                window.root.destroy()

    def test_create_starts_from_proxy_only_then_starts_phone(self):
        class HiddenRoot(ctk.CTk):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.withdraw()
        with patch.object(desktop.ctk, 'CTk', HiddenRoot), \
             patch.object(desktop, 'load_settings', return_value=AppSettings(morelogin_enabled=True)), \
             patch.object(desktop, 'list_cloud_phones', return_value=[]), \
             patch.object(desktop, 'create_cloud_phone', return_value='123') as create, \
             patch.object(desktop.StartCoordinator, 'start') as start, \
             patch.object(desktop, 'show_phone_window_async'), \
             patch.object(desktop, 'prepare_amazon', return_value='127.0.0.1:49100') as prepare, \
             patch.object(desktop.Window, '_start_post_menu') as post_menu, \
             patch.object(desktop, 'run_batch') as swarmote:
            window = desktop.Window()
            try:
                for key, value in {'host': 'proxy.example', 'port': '1080',
                                   'username': 'user', 'proxy_password': 'password'}.items():
                    window.values[0][key].set(value)
                window._start()
                end = time.monotonic() + 5
                while time.monotonic() < end and (window.running or not create.called):
                    window.root.update()
                    time.sleep(.05)
                create.assert_called_once()
                self.assertEqual(create.call_args.args[0], 'q1')
                self.assertEqual(create.call_args.args[1].host, 'proxy.example')
                self.assertIsNone(window.jobs[0].account)
                start.assert_called_once()
                prepare.assert_called_once()
                post_menu.assert_called_once_with(0)
                self.assertEqual(window.phone_serials[0], '127.0.0.1:49100')
                self.assertIn('nối Amazon', window.status[0][0])
                self.assertEqual(window.status[0][1], 'morelogin_running_wait')
                self.assertEqual(desktop.status_title(window.status[0][1]), 'Đã mở máy')
                swarmote.assert_not_called()
            finally:
                for callback in window.root.tk.call('after', 'info'):
                    window.root.after_cancel(callback)
                window.root.destroy()

    def test_morelogin_blocks_web_mode_before_creating_phone(self):
        class HiddenRoot(ctk.CTk):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.withdraw()
        selected = AppSettings(account_flow_mode='reg_by_web', morelogin_enabled=True)
        with patch.object(desktop.ctk, 'CTk', HiddenRoot), \
             patch.object(desktop, 'load_settings', return_value=selected), \
             patch.object(desktop, 'list_cloud_phones', return_value=[]), \
             patch.object(desktop.messagebox, 'showerror') as error, \
             patch.object(desktop, 'create_cloud_phone') as create:
            window = desktop.Window()
            try:
                for key, value in {'host': 'proxy.example', 'port': '1080',
                                   'username': 'user', 'proxy_password': 'password'}.items():
                    window.values[0][key].set(value)
                window._start()
                error.assert_called_once()
                create.assert_not_called()
                self.assertEqual(window.jobs, {})
            finally:
                for callback in window.root.tk.call('after', 'info'):
                    window.root.after_cancel(callback)
                window.root.destroy()

    def test_morelogin_menu_uses_shared_login_factory_and_saved_settings(self):
        class HiddenRoot(ctk.CTk):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.withdraw()
        from unittest.mock import Mock
        with patch.object(desktop.ctk, 'CTk', HiddenRoot), \
             patch.object(desktop, 'load_settings', return_value=AppSettings(morelogin_enabled=True)), \
             patch.object(desktop, 'list_cloud_phones', return_value=[]):
            window = desktop.Window()
            try:
                window.jobs[0] = RunJob(0, window.draft.batch_id, None,
                    account=AccountData('+12345678901', 'Example', 'password', 'https://example.com/'))
                window.phone_serials[0] = '127.0.0.1:49100'
                window.morelogin_flow_settings[0] = AppSettings(account_flow_mode='login',
                    login_followup='card_only', two_fa_enabled=True, morelogin_enabled=True)
                factory = Mock(return_value=(PostMenuStep('example', lambda *_: None),))
                window.post_menu_step_factories[0] = factory
                with patch.object(desktop.threading, 'Thread') as worker:
                    window._start_post_menu(0)
                factory.assert_called_once()
                self.assertEqual(factory.call_args.args[0].serial, '127.0.0.1:49100')
                state = window.post_menu_sessions[0].registration
                self.assertEqual(state.flow_mode, 'login')
                self.assertEqual(state.login_followup, 'card_only')
                self.assertTrue(state.two_fa_enabled)
                worker.return_value.start.assert_called_once()
            finally:
                for callback in window.root.tk.call('after', 'info'):
                    window.root.after_cancel(callback)
                window.root.destroy()

    def test_morelogin_without_account_waits_and_can_continue_after_pasting(self):
        class HiddenRoot(ctk.CTk):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.withdraw()
        chosen = AppSettings(account_flow_mode='create', morelogin_enabled=True)
        with patch.object(desktop.ctk, 'CTk', HiddenRoot), \
             patch.object(desktop, 'load_settings', return_value=chosen), \
             patch.object(desktop, 'list_cloud_phones', return_value=[]):
            window = desktop.Window()
            try:
                window.jobs[0] = RunJob(0, window.draft.batch_id, None)
                window.phone_serials[0] = '127.0.0.1:49100'
                window.morelogin_flow_settings[0] = chosen
                window.draft.locked = True
                window._start_post_menu(0)
                index, message, state, _ = window.events.get_nowait()
                self.assertEqual((index, state), (0, 'morelogin_needs_account'))
                window.status[0] = (message, state)
                window.running = True
                self.assertTrue(window._can_edit_account_row(0))
                self.assertTrue(window._may_continue(0, state, False))
            finally:
                for callback in window.root.tk.call('after', 'info'):
                    window.root.after_cancel(callback)
                window.root.destroy()

    def test_morelogin_adopts_valid_row_already_in_tool_when_menu_is_ready(self):
        class HiddenRoot(ctk.CTk):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.withdraw()
        chosen = AppSettings(account_flow_mode='create', morelogin_enabled=True)
        with patch.object(desktop.ctk, 'CTk', HiddenRoot), \
             patch.object(desktop, 'load_settings', return_value=chosen), \
             patch.object(desktop, 'list_cloud_phones', return_value=[]):
            window = desktop.Window()
            try:
                window.jobs[0] = RunJob(0, window.draft.batch_id, None)
                window.phone_serials[0] = '127.0.0.1:49100'
                window.morelogin_flow_settings[0] = chosen
                for key, value in {'phone': '12025550101', 'amazon_password': 'testpass',
                                   'full_name': 'Example Person',
                                   'otp_url': 'https://apifc.net/smsrecord?token=fake1'}.items():
                    window.values[0][key].set(value)
                window.draft.locked = True
                with patch.object(desktop.threading, 'Thread') as worker:
                    window._start_post_menu(0)
                self.assertEqual(window.jobs[0].account.phone, '12025550101')
                self.assertEqual(window.post_menu_sessions[0].registration.flow_mode, 'create')
                worker.return_value.start.assert_called_once()
                window.post_menu_sessions.clear()
                window.jobs[0] = RunJob(0, window.draft.batch_id, None)
                window.values[0]['phone'].set('not-a-phone')
                window._start_post_menu(0)
                _index, message, state, _name = window.events.get_nowait()
                self.assertEqual(state, 'morelogin_needs_account')
                self.assertIn('SĐT', message)
                self.assertNotIn('testpass', message)
            finally:
                for callback in window.root.tk.call('after', 'info'):
                    window.root.after_cancel(callback)
                window.root.destroy()
