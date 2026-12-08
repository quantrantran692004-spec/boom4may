"""MoreLogin Cloud Phone creation; per-row markers prevent duplicate submissions."""
from dataclasses import dataclass, field
import ipaddress
import json
import socket
import ssl
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, ProxyHandler

from .cloud import MoreLoginError, list_cloud_phones


@dataclass
class CreateState:
    proxy_sent: bool = False
    proxy_id: str = ''
    create_sent: bool = False
    phone_id: str = ''
    renamed: bool = False
    complete: bool = False
    start_sent: bool = False
    start_confirmed: bool = False
    install_sent: bool = False
    app_launch_sent: bool = False
    menu_ready: bool = False
    bridge: object = field(default=None, repr=False, compare=False)


def _read_exact(sock, count):
    result = b''
    while len(result) < count:
        data = sock.recv(count - len(result))
        if not data:
            raise MoreLoginError('Proxy đóng kết nối khi kiểm tra mạng')
        result += data
    return result


def check_socks5(proxy):
    """Check authenticated SOCKS5 and a real HTTPS request through it."""
    try:
        username, password = proxy.username.encode(), proxy.password.encode()
        if len(username) > 255 or len(password) > 255:
            raise MoreLoginError('Tài khoản hoặc mật khẩu proxy quá dài')
        with socket.create_connection((proxy.host, proxy.port), timeout=8) as conn:
            conn.settimeout(8)
            conn.sendall(b'\x05\x01\x02')
            if _read_exact(conn, 2) != b'\x05\x02':
                raise MoreLoginError('Proxy không hỗ trợ xác thực SOCKS5')
            conn.sendall(b'\x01' + bytes([len(username)]) + username + bytes([len(password)]) + password)
            if _read_exact(conn, 2) != b'\x01\x00':
                raise MoreLoginError('Xác thực proxy không thành công')
            host = b'api.ipify.org'
            conn.sendall(b'\x05\x01\x00\x03' + bytes([len(host)]) + host + b'\x01\xbb')
            head = _read_exact(conn, 4)
            if head[:2] != b'\x05\x00':
                raise MoreLoginError('Proxy không kết nối được Internet')
            size = {1: 4, 4: 16}.get(head[3])
            if head[3] == 3:
                size = _read_exact(conn, 1)[0]
            if size is None:
                raise MoreLoginError('Phản hồi SOCKS5 không hợp lệ')
            _read_exact(conn, size + 2)
            with ssl.create_default_context().wrap_socket(conn, server_hostname='api.ipify.org') as tls:
                tls.sendall(b'GET / HTTP/1.1\r\nHost: api.ipify.org\r\nConnection: close\r\n\r\n')
                response = b''
                while len(response) < 8192:
                    part = tls.recv(2048)
                    if not part:
                        break
                    response += part
            head, body = response.split(b'\r\n\r\n', 1)
            if not head.startswith(b'HTTP/1.1 200') and not head.startswith(b'HTTP/1.0 200'):
                raise MoreLoginError('Kiểm tra Internet qua proxy thất bại')
            ipaddress.ip_address(body.decode('ascii').strip())
    except MoreLoginError:
        raise
    except (OSError, ValueError, UnicodeError):
        raise MoreLoginError('Không kiểm tra được kết nối Internet qua proxy') from None


def _post(path, data, token):
    headers = {'Content-Type': 'application/json'}
    if token.strip():
        headers['Authorization'] = token.strip()
    request = Request('http://127.0.0.1:40000' + path,
                      data=json.dumps(data).encode(), headers=headers, method='POST')
    try:
        with build_opener(ProxyHandler({})).open(request, timeout=15) as response:
            result = json.load(response)
    except HTTPError as exc:
        raise MoreLoginError(f'MoreLogin trả HTTP {exc.code}; kiểm tra trước khi thử lại') from None
    except (URLError, TimeoutError, OSError, ValueError):
        raise MoreLoginError('MoreLogin chưa xác nhận kết quả; kiểm tra trước khi thử lại') from None
    if not isinstance(result, dict) or result.get('code') != 0:
        code = result.get('code') if isinstance(result, dict) else None
        raise MoreLoginError(f'MoreLogin từ chối thao tác (mã {code}); kiểm tra trước khi thử lại')
    return result.get('data')


def _matching_existing_phone(name, proxy, token):
    """Reuse only a unique phone whose saved proxy credentials match this row."""
    matches = [p for p in list_cloud_phones(token) if p.name.casefold() == name.casefold()]
    if not matches:
        return None
    if len(matches) != 1:
        raise MoreLoginError('Có nhiều Profile cùng tên; kiểm tra MoreLogin')
    phone = matches[0]
    page = 1
    while page <= 10000:
        data = _post('/api/cloudphone/page', {'pageNo': page, 'pageSize': 100}, token)
        if not isinstance(data, dict) or not isinstance(data.get('dataList'), list):
            raise MoreLoginError('Không đọc được proxy của Profile có sẵn')
        rows = [x for x in data['dataList'] if str(x.get('id')) == phone.id]
        if rows:
            proxy_info = rows[0].get('proxy') or {}
            proxy_id = proxy_info.get('id')
            break
        if page >= int(data.get('pages', 0)):
            raise MoreLoginError('Không tìm thấy thông tin proxy của Profile có sẵn')
        page += 1
    else:
        raise MoreLoginError('Không xác minh được Profile có sẵn')
    if not proxy_id:
        raise MoreLoginError('Profile đã có nhưng chưa xác minh được proxy cùng hàng')
    proxies = _post('/api/proxyInfo/page', {'pageNo': 1, 'pageSize': 100, 'id': proxy_id}, token)
    rows = proxies.get('dataList', []) if isinstance(proxies, dict) else []
    rows = [x for x in rows if str(x.get('id')) == str(proxy_id)]
    if len(rows) != 1:
        raise MoreLoginError('Không xác minh được proxy của Profile có sẵn')
    saved = rows[0]
    if (str(saved.get('proxyIp') or '').casefold() != proxy.host.casefold() or
            str(saved.get('proxyPort') or '') != str(proxy.port) or
            saved.get('username') != proxy.username or saved.get('password') != proxy.password or
            saved.get('proxyType') != 2):
        raise MoreLoginError('Profile cùng tên có proxy khác hoặc không đọc đủ thông tin; kiểm tra MoreLogin')
    return phone, str(proxy_id)


def create_cloud_phone(name, proxy, state, token='', stop=None, progress=lambda _: None):
    """Create one Android 13 phone, assign its proxy and name; never power it on."""
    def cancelled():
        return stop is not None and stop.is_set()
    if state.complete:
        return state.phone_id
    if cancelled():
        raise MoreLoginError('Đã dừng trước khi tạo Profile')
    if state.create_sent and not state.phone_id:
        raise MoreLoginError('Đã gửi tạo máy nhưng chưa nhận ID; kiểm tra MoreLogin trước khi thử lại')
    if state.proxy_sent and not state.proxy_id:
        raise MoreLoginError('Đã gửi tạo proxy nhưng chưa nhận ID; kiểm tra MoreLogin trước khi thử lại')
    if not state.create_sent:
        progress('Đang kiểm tra Profile có sẵn')
        existing = _matching_existing_phone(name, proxy, token)
        if existing:
            phone, proxy_id = existing
            state.proxy_sent = state.create_sent = state.renamed = True
            state.proxy_id, state.phone_id = proxy_id, phone.id
    if not state.create_sent:
        progress('Đang kiểm tra proxy')
        check_socks5(proxy)
        if cancelled():
            raise MoreLoginError('Đã dừng trước khi tạo Profile')
        if not state.proxy_id:
            progress('Đang lưu proxy')
            state.proxy_sent = True
            proxy_id = _post('/api/proxyInfo/add', {'proxyIp': proxy.host, 'proxyPort': proxy.port,
                             'proxyProvider': 2, 'proxyName': name, 'username': proxy.username,
                             'password': proxy.password}, token)
            if proxy_id is None or str(proxy_id) in {'', '0'}:
                raise MoreLoginError('MoreLogin chưa trả ID proxy; kiểm tra trước khi thử lại')
            state.proxy_id = str(proxy_id)
        if cancelled():
            raise MoreLoginError('Đã dừng trước khi tạo Profile; proxy đã lưu')
        progress('Đang tạo Cloud Phone Android 13')
        state.create_sent = True
        ids = _post('/api/cloudphone/create', {'skuId': '10013', 'quantity': 1,
                    'proxyId': state.proxy_id}, token)
        if not isinstance(ids, list) or len(ids) != 1 or not ids[0]:
            raise MoreLoginError('MoreLogin chưa trả ID máy; kiểm tra trước khi thử lại')
        state.phone_id = str(ids[0])
    if cancelled():
        raise MoreLoginError('Đã tạo máy; dừng trước khi đặt tên')
    if not state.renamed:
        progress('Đang đặt tên Profile')
        _post('/api/cloudphone/edit/batch', {'id': [state.phone_id], 'envName': name}, token)
        state.renamed = True
    progress('Đang xác nhận Profile')
    for _ in range(40):
        if cancelled():
            raise MoreLoginError('Đã gửi tạo máy; dừng chờ xác nhận')
        matches = [p for p in list_cloud_phones(token) if p.id == state.phone_id]
        if len(matches) == 1 and matches[0].name == name and matches[0].status in {2, 3, 4}:
            state.complete = True
            return state.phone_id
        if matches and matches[0].status == 1:
            raise MoreLoginError('MoreLogin báo tạo Cloud Phone thất bại')
        if stop is not None:
            stop.wait(.5)
        else:
            time.sleep(.5)
    raise MoreLoginError('Đã gửi tạo máy nhưng chưa xác nhận sẵn sàng; bấm Tiếp tục để kiểm tra lại')
