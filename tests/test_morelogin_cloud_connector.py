import io
import json
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError

from morelogin_cloud.cloud import MoreLoginError, list_cloud_phones


def response(data):
    return io.BytesIO(json.dumps(data).encode())


class MoreLoginConnectorTests(unittest.TestCase):
    def test_reads_all_pages_and_does_not_expose_adb_credentials(self):
        opener = Mock()
        opener.open.side_effect = [
            response({'code': 0, 'data': {'pages': '2', 'dataList': [
                {'id': '1234567890123456789', 'envName': 'q1', 'envStatus': 4,
                 'adbInfo': {'adbPassword': 'example-secret'}}]}}),
            response({'code': 0, 'data': {'pages': '2', 'dataList': [
                {'id': '2', 'envName': 'q2', 'envStatus': 2}]}})]
        with patch('morelogin_cloud.cloud.build_opener', return_value=opener):
            phones = list_cloud_phones('test-token')
        self.assertEqual([(p.id, p.name, p.status) for p in phones],
                         [('1234567890123456789', 'q1', 4), ('2', 'q2', 2)])
        self.assertNotIn('example-secret', repr(phones))
        self.assertEqual(opener.open.call_count, 2)
        first = opener.open.call_args_list[0].args[0]
        self.assertEqual(first.get_header('Authorization'), 'test-token')
        self.assertEqual(first.full_url, 'http://127.0.0.1:40000/api/cloudphone/page')
        second = opener.open.call_args_list[1].args[0]
        self.assertEqual(json.loads(second.data)['pageNo'], 2)

    def test_empty_phone_list_is_success(self):
        opener = Mock()
        opener.open.return_value = response({'code': 0, 'data': {'pages': '0', 'dataList': []}})
        with patch('morelogin_cloud.cloud.build_opener', return_value=opener):
            self.assertEqual(list_cloud_phones(), [])

    def test_authentication_error_does_not_expose_token(self):
        opener = Mock()
        opener.open.side_effect = HTTPError('http://127.0.0.1:40000', 401, 'bad', {}, None)
        with patch('morelogin_cloud.cloud.build_opener', return_value=opener):
            with self.assertRaises(MoreLoginError) as raised:
                list_cloud_phones('secret-token')
        self.assertIn('token', str(raised.exception))
        self.assertNotIn('secret-token', str(raised.exception))

    def test_business_error_shows_numeric_code_without_message_or_token(self):
        opener = Mock()
        opener.open.return_value = response({'code': 1234, 'msg': 'secret-token'})
        with patch('morelogin_cloud.cloud.build_opener', return_value=opener):
            with self.assertRaises(MoreLoginError) as raised:
                list_cloud_phones('secret-token')
        self.assertIn('1234', str(raised.exception))
        self.assertNotIn('secret-token', str(raised.exception))
