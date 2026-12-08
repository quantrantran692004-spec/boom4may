import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from amazon_android import random_prefix as flow
from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.post_menu import AttemptDeadline, RegistrationState
from amazon_android.runner import RunJob


class MoreLoginRandomTests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone('127.0.0.1:5001')
        self.job = RunJob(0, 'morelogin-timing', None)
        self.stop = threading.Event()
        self.deadline = AttemptDeadline(None)
        self.reader = Mock(serial=self.phone.serial, relay_owner_pid=99)
        self.menu = [{'text': 'Shop by category', 'bounds': '[10,10][330,40]'},
                     {'text': 'Pets', 'bounds': '[20,100][330,160]'}]

    def test_prefix_relay_has_enough_time_for_cold_reader(self):
        self.reader.call.return_value = self.menu
        with patch('amazon_android.isolated_reader.current', return_value=self.reader):
            self.assertEqual(flow._prefix_nodes(self.phone, self.deadline, self.stop), self.menu)
        self.assertEqual(self.reader.call.call_args.args[:2], ('read', 35))

    def test_prefix_failed_or_empty_relay_read_never_guesses_a_position(self):
        for result in (ToolError('read failed'), []):
            with self.subTest(result=type(result).__name__):
                self.reader.reset_mock()
                if isinstance(result, Exception):
                    self.reader.call.side_effect = result
                else:
                    self.reader.call.side_effect = None
                    self.reader.call.return_value = result
                state = RegistrationState(morelogin_country_fallback=True)
                step = flow.build_random_steps(self.phone, lambda _: None, registration=state)[0]
                with patch('amazon_android.isolated_reader.current', return_value=self.reader), \
                     patch.object(flow, '_size', return_value=(420, 840)), \
                     patch.object(flow, 'amazon_is_foreground', return_value=False), \
                     patch.object(flow, 'cloud_adb') as adb:
                    with self.assertRaises(flow._PrefixRecoveryStop):
                        step.action(self.job, self.deadline, self.stop)
                adb.assert_not_called()
                self.assertNotIn(1, state.prefix_completed)

    def test_prefix_visual_fallback_after_tap_continues_without_tapping_twice(self):
        page = [{'text': 'Search in Deals', 'bounds': '[20,20][330,70]'}]
        self.reader.call.side_effect = [self.menu, ToolError('read failed'), page]
        state = RegistrationState(morelogin_country_fallback=True)
        step = flow.build_random_steps(self.phone, lambda _: None, registration=state)[0]
        with patch('amazon_android.isolated_reader.current', return_value=self.reader), \
             patch.object(flow, '_size', return_value=(420, 840)), \
             patch.object(flow, 'amazon_is_foreground', return_value=True), \
             patch.object(flow, 'wait_until'), patch.object(flow, 'scroll_view'), \
             patch.object(flow, 'cloud_adb') as adb:
            step.action(self.job, self.deadline, self.stop)
        self.assertEqual(adb.call_count, 1)
        self.assertIn(1, state.prefix_completed)

    def test_prefix_unreadable_page_falls_back_only_when_amazon_is_foreground(self):
        self.reader.call.side_effect = ToolError('read failed')
        with patch('amazon_android.isolated_reader.current', return_value=self.reader), \
             patch.object(flow, 'amazon_is_foreground', return_value=True):
            self.assertEqual(flow._prefix_nodes(self.phone, self.deadline, self.stop), [])
        self.assertEqual([call.args[0] for call in self.reader.call.call_args_list], ['read', 'visual'])

    def test_tail_menu_relay_has_enough_time_for_cold_reader(self):
        with patch('amazon_android.isolated_reader.current', return_value=self.reader), \
             patch.object(flow, '_read_nodes', return_value=self.menu) as read, \
             patch.object(flow, 'amazon_is_foreground', return_value=True):
            self.assertEqual(flow._tail_menu(self.phone, self.deadline, self.stop), self.menu)
        self.assertEqual(read.call_args.args[1].seconds, 35)

    def test_tail_unreadable_page_does_not_scroll_or_back(self):
        state = RegistrationState(flow_mode='create', create_pressed=True,
                                  morelogin_country_fallback=True, tail_viewed={13})
        step = flow.build_tail_steps(self.phone, state)[1]
        with patch('amazon_android.isolated_reader.current', return_value=self.reader), \
             patch.object(flow, '_read_nodes', side_effect=ToolError('read failed')), \
             patch.object(flow, '_scroll_up') as scroll, patch.object(flow, 'cloud_adb') as adb:
            with self.assertRaises(flow._PrefixRecoveryStop):
                step.action(self.job, self.deadline, self.stop)
        scroll.assert_not_called()
        adb.assert_not_called()
        self.assertNotIn(13, state.tail_completed)

    def test_prefix_all_steps_keep_view_times_after_page_read(self):
        for number in (1, 2, 3):
            for extra in (0, 1, 2):
                with self.subTest(number=number, extra=extra):
                    clock = [100.0]
                    times = {}
                    state = RegistrationState(morelogin_country_fallback=True)
                    tapped = [False]

                    def read(*_args):
                        if tapped[0] and 'observed' not in times:
                            clock[0] += 2
                            times['observed'] = clock[0]
                        return self.menu

                    def adb(_phone, *args, **_kwargs):
                        if args[:3] == ('shell', 'input', 'tap'):
                            tapped[0] = True
                            times['tap'] = clock[0]
                        if args[:3] == ('shell', 'input', 'swipe'):
                            times['scroll'] = clock[0]
                        return SimpleNamespace(stdout='Physical size: 420x840')

                    def wait(seconds):
                        clock[0] += seconds
                        return False

                    with patch.object(flow.time, 'monotonic', side_effect=lambda: clock[0]), \
                         patch.object(flow, '_prefix_nodes', side_effect=read), \
                         patch.object(flow, 'amazon_is_foreground', return_value=True), \
                         patch.object(flow, 'cloud_adb', side_effect=adb), \
                         patch.object(flow.secrets, 'randbelow', return_value=extra), \
                         patch.object(self.stop, 'wait', side_effect=wait):
                        flow.build_random_steps(self.phone, lambda _: None, registration=state)[number - 1].action(
                            self.job, self.deadline, self.stop)
                    self.assertIn(number, state.prefix_completed)
                    if number in (1, 2):
                        self.assertEqual(times['scroll'] - times['observed'], 4)
                        self.assertEqual(clock[0] - times['scroll'], 9 + extra)
                    else:
                        self.assertNotIn('scroll', times)
                        self.assertEqual(clock[0] - times['observed'], 13 + extra)

    def test_tail_all_steps_keep_waits_before_and_after_scroll(self):
        page = [{'text': 'Pet products', 'bounds': '[20,100][330,160]'}]
        for mode in ('create', 'login'):
            for number in (13, 14, 15):
                with self.subTest(mode=mode, number=number):
                    clock = [100.0]
                    times = {}
                    state = RegistrationState(flow_mode=mode, morelogin_country_fallback=True,
                                              create_pressed=mode == 'create',
                                              login_verify_pressed=mode == 'login')
                    state.tail_choices.update({step: f'prior-{step}' for step in (13, 14) if step < number})
                    duration = (25 if number == 15 else 10) if mode == 'create' else (6 if number == 15 else 3)

                    def wait(seconds):
                        clock[0] += seconds
                        return False

                    def read(*_args, **_kwargs):
                        clock[0] += 2
                        times['observed'] = clock[0]
                        return page

                    with patch.object(flow.time, 'monotonic', side_effect=lambda: clock[0]), \
                         patch.object(flow, '_tail_menu', return_value=self.menu), \
                         patch.object(flow, '_read_nodes', side_effect=read), \
                         patch.object(flow, '_tap', side_effect=lambda *_: times.update(tap=clock[0])), \
                         patch.object(flow, '_scroll_up', side_effect=lambda *_a, **_k: times.update(scroll=clock[0])), \
                         patch.object(flow, 'cloud_adb', side_effect=lambda *_a, **_k: times.update(back=clock[0])), \
                         patch.object(flow, 'amazon_is_foreground', return_value=True), \
                         patch.object(self.stop, 'wait', side_effect=wait):
                        flow.build_tail_steps(self.phone, state)[number - 12].action(
                            self.job, self.deadline, self.stop)
                    self.assertEqual(times['observed'] - times['tap'], duration + 2)
                    self.assertEqual(times['scroll'] - times['observed'], 4)
                    self.assertEqual(times['back'] - times['scroll'], duration)
                    self.assertIn(number, state.tail_completed)


if __name__ == '__main__':
    unittest.main()
