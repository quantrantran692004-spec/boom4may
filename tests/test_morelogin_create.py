import threading
import unittest
from unittest.mock import patch

from amazon_android.swarmote_desktop import ProxyConfig
from morelogin_cloud.cloud import MoreLoginError, Phone
from morelogin_cloud.create import CreateState, create_cloud_phone


class MoreLoginCreateTests(unittest.TestCase):
    def setUp(self):
        self.proxy = ProxyConfig('socks5', 'proxy.example', 1080, 'user', 'pass')

    def test_checks_proxy_creates_phone_with_own_proxy_and_names_it(self):
        state = CreateState()
        messages = []
        with patch('morelogin_cloud.create.check_socks5') as check, \
             patch('morelogin_cloud.create.list_cloud_phones', side_effect=[[], [Phone('99', 'q1', 2)]]), \
             patch('morelogin_cloud.create._post', side_effect=['42', ['99'], None]) as post:
            result = create_cloud_phone('q1', self.proxy, state, progress=messages.append)
        self.assertEqual(result, '99')
        check.assert_called_once_with(self.proxy)
        calls = post.call_args_list
        self.assertEqual(calls[0].args[0], '/api/proxyInfo/add')
        self.assertEqual(calls[0].args[1]['username'], 'user')
        self.assertEqual(calls[1].args[1], {'skuId': '10013', 'quantity': 1, 'proxyId': '42'})
        self.assertIn('Đang tạo Cloud Phone Android 13', messages)
        self.assertEqual(calls[2].args[1], {'id': ['99'], 'envName': 'q1'})
        self.assertTrue(state.complete)

    def test_create_timeout_does_not_submit_twice(self):
        state = CreateState(proxy_sent=True, proxy_id='42')
        with patch('morelogin_cloud.create.check_socks5'), \
             patch('morelogin_cloud.create.list_cloud_phones', return_value=[]), \
             patch('morelogin_cloud.create._post', side_effect=MoreLoginError('timeout')) as post:
            for _ in range(2):
                with self.assertRaises(MoreLoginError):
                    create_cloud_phone('q1', self.proxy, state)
        post.assert_called_once()
        self.assertTrue(state.create_sent)

    def test_resume_renames_known_phone_without_recreating(self):
        state = CreateState(proxy_sent=True, proxy_id='42', create_sent=True, phone_id='99')
        with patch('morelogin_cloud.create.check_socks5') as check, \
             patch('morelogin_cloud.create.list_cloud_phones', return_value=[Phone('99', 'q1', 2)]), \
             patch('morelogin_cloud.create._post', return_value=None) as post:
            create_cloud_phone('q1', self.proxy, state)
        check.assert_not_called()
        self.assertEqual(post.call_count, 1)
        self.assertEqual(post.call_args.args[0], '/api/cloudphone/edit/batch')

    def test_existing_name_prevents_mutation(self):
        with patch('morelogin_cloud.create.check_socks5'), \
             patch('morelogin_cloud.create.list_cloud_phones', return_value=[Phone('9', 'Q1', 2)]), \
             patch('morelogin_cloud.create._post', return_value={'pages': '1', 'dataList': [
                 {'id': '9', 'proxy': {'id': '42'}}]}) as post:
            with self.assertRaises(MoreLoginError):
                create_cloud_phone('q1', self.proxy, CreateState())
        self.assertTrue(all(call.args[0] in {'/api/cloudphone/page', '/api/proxyInfo/page'}
                            for call in post.call_args_list))

    def test_existing_phone_with_matching_proxy_is_reused_without_creating(self):
        state = CreateState()
        saved = {'id': '42', 'proxyIp': 'proxy.example', 'proxyPort': 1080,
                 'username': 'user', 'password': 'pass', 'proxyType': 2}
        with patch('morelogin_cloud.create.check_socks5') as check, \
             patch('morelogin_cloud.create.list_cloud_phones', return_value=[Phone('9', 'q1', 2)]), \
             patch('morelogin_cloud.create._post', side_effect=[
                 {'pages': '1', 'dataList': [{'id': '9', 'proxy': {'id': '42'}}]},
                 {'dataList': [saved]}]) as post:
            self.assertEqual(create_cloud_phone('q1', self.proxy, state), '9')
        self.assertTrue(state.complete)
        check.assert_not_called()
        self.assertEqual([c.args[0] for c in post.call_args_list],
                         ['/api/cloudphone/page', '/api/proxyInfo/page'])

    def test_existing_phone_with_different_password_is_not_reused(self):
        state = CreateState()
        saved = {'id': '42', 'proxyIp': 'proxy.example', 'proxyPort': 1080,
                 'username': 'user', 'password': 'different', 'proxyType': 2}
        with patch('morelogin_cloud.create.list_cloud_phones', return_value=[Phone('9', 'q1', 2)]), \
             patch('morelogin_cloud.create._post', side_effect=[
                 {'pages': '1', 'dataList': [{'id': '9', 'proxy': {'id': '42'}}]},
                 {'dataList': [saved]}]) as post:
            with self.assertRaises(MoreLoginError):
                create_cloud_phone('q1', self.proxy, state)
        self.assertFalse(state.complete)
        self.assertFalse(state.create_sent)
        self.assertEqual(len(post.call_args_list), 2)

    def test_stop_before_creation_does_not_mutate(self):
        stop = threading.Event()
        stop.set()
        with patch('morelogin_cloud.create.check_socks5'), \
             patch('morelogin_cloud.create._post') as post:
            with self.assertRaises(MoreLoginError):
                create_cloud_phone('q1', self.proxy, CreateState(), stop=stop)
        post.assert_not_called()

    def test_failed_network_check_never_creates_proxy_or_phone(self):
        state = CreateState()
        with patch('morelogin_cloud.create.check_socks5', side_effect=MoreLoginError('network error')), \
             patch('morelogin_cloud.create.list_cloud_phones', return_value=[]), \
             patch('morelogin_cloud.create._post') as post:
            with self.assertRaises(MoreLoginError):
                create_cloud_phone('q1', self.proxy, state)
        post.assert_not_called()
        self.assertFalse(state.proxy_sent)
        self.assertFalse(state.create_sent)
