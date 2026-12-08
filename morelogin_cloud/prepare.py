"""Prepare the MoreLogin Android app and bridge its ADB to the shared app flow."""
import ipaddress
import re
import select
import shlex
import socket
import socketserver
import subprocess
import sys
import threading
import time

from amazon_android.cloud import CloudPhone, amazon_is_foreground, cloud_adb, swarmote_adb_path
from amazon_android.core import AMAZON_PACKAGE, ToolError
from amazon_android.home_menu import open_home_menu, _nodes, _notification_allow_button, _tap, MenuReadUnavailable
from .cloud import MoreLoginError
from .create import _post


def _stopped(stop):
    if stop.is_set():
        raise MoreLoginError('Đã dừng máy này')


def _installed(phone_id, token):
    apps = _post('/api/cloudphone/app/installedList', {'id': phone_id}, token)
    if not isinstance(apps, list):
        raise MoreLoginError('Không đọc được danh sách ứng dụng của máy')
    return any(isinstance(a, dict) and a.get('packageName') == AMAZON_PACKAGE for a in apps)


def ensure_amazon_installed(phone_id, state, token, stop, progress=lambda _: None):
    _stopped(stop)
    progress('Kiểm tra Amazon Shopping')
    if _installed(phone_id, token):
        return
    if not state.install_sent:
        data = _post('/api/cloudphone/app/page', {'appName': 'Amazon', 'pageNum': 1, 'pageSize': 100}, token)
        if not isinstance(data, dict) or not isinstance(data.get('dataList'), list):
            raise MoreLoginError('Không đọc được danh mục ứng dụng MoreLogin')
        apps = [a for a in data['dataList'] if isinstance(a, dict) and a.get('packageName') == AMAZON_PACKAGE]
        if len(apps) != 1:
            raise MoreLoginError('Không tìm thấy Amazon Shopping duy nhất trong danh mục')
        versions = apps[0].get('appVersionList') or []
        if not versions or not versions[0].get('id'):
            raise MoreLoginError('Không đọc được phiên bản Amazon Shopping')
        _stopped(stop)
        progress('Đang cài Amazon Shopping')
        state.install_sent = True
        accepted = _post('/api/cloudphone/app/install',
                         {'id': phone_id, 'appVersionId': str(versions[0]['id'])}, token)
        if accepted is not True:
            raise MoreLoginError('MoreLogin chưa xác nhận lệnh cài Amazon')
    deadline = time.monotonic() + 180
    while time.monotonic() < deadline:
        _stopped(stop)
        if _installed(phone_id, token):
            return
        stop.wait(1)
    raise MoreLoginError('Đã gửi cài Amazon nhưng chưa thấy app; kiểm tra máy rồi Tiếp tục')


class _RelayServer(socketserver.ThreadingTCPServer):
    daemon_threads = True
    allow_reuse_address = False


class _RelayHandler(socketserver.BaseRequestHandler):
    def handle(self):
        try:
            with self.server.open_remote() as remote:
                self.request.settimeout(None)
                remote.settimeout(None)
                sockets = (self.request, remote)
                while True:
                    ready, _, _ = select.select(sockets, [], [], 20)
                    if not ready and self.server.closing.is_set():
                        return
                    for source in ready:
                        chunk = source.recv(65536)
                        if not chunk:
                            return
                        (remote if source is self.request else self.request).sendall(chunk)
        except (OSError, EOFError):
            return


class LocalAdbBridge:
    def __init__(self, address, port):
        self.server = _RelayServer(('127.0.0.1', 0), _RelayHandler)
        self.server.remote = (address, port)
        self.server.open_remote = lambda: socket.create_connection(self.server.remote, timeout=10)
        self.server.closing = threading.Event()
        self.serial = f'127.0.0.1:{self.server.server_address[1]}'
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def close(self):
        self.server.closing.set()
        self.server.shutdown()
        self.server.server_close()


def _ssh_details(command):
    """Parse only MoreLogin's SSH forwarding syntax; never execute API text."""
    try:
        parts = shlex.split(command)
        if not parts or parts.pop(0) != 'ssh':
            raise ValueError()
        destination = forward = port = None
        while parts:
            part = parts.pop(0)
            if part in ('-N', '-f', '-Nf', '-fN'):
                continue
            if part in ('-p', '-L'):
                value = parts.pop(0)
                if part == '-p' and port is None:
                    port = int(value)
                elif part == '-L' and forward is None:
                    forward = value
                else:
                    raise ValueError()
            elif part in ('-oStrictHostKeyChecking=no', '-oStrictHostKeyChecking=accept-new'):
                continue
            elif not part.startswith('-') and destination is None:
                destination = part
            else:
                raise ValueError()
        match = re.fullmatch(r'([A-Za-z0-9_.-]+)@([A-Za-z0-9_.-]+)', destination or '')
        tunnel = re.fullmatch(r'(\d+):(localhost|127\.0\.0\.1):(\d+)', forward or '')
        if not match or not tunnel or not port or not 1 <= port <= 65535:
            raise ValueError()
        if not all(1 <= int(n) <= 65535 for n in (tunnel[1], tunnel[3])):
            raise ValueError()
        return match[1], match[2], port, int(tunnel[3])
    except (ValueError, IndexError, TypeError):
        raise MoreLoginError('Thông tin SSH ADB của máy không hợp lệ') from None


class SshAdbBridge(LocalAdbBridge):
    def __init__(self, command, password):
        import paramiko
        username, host, port, remote_port = _ssh_details(command)
        client = paramiko.SSHClient()
        # The API supplies its own SSH endpoint and host-key policy.
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            client.connect(host, port=port, username=username, password=password,
                           look_for_keys=False, allow_agent=False, timeout=10,
                           auth_timeout=10, banner_timeout=10)
            transport = client.get_transport()
            super().__init__('127.0.0.1', remote_port)
            self.client = client
            self.server.open_remote = lambda: transport.open_channel(
                'direct-tcpip', ('127.0.0.1', remote_port), ('127.0.0.1', 0), timeout=10)
        except Exception:
            client.close()
            raise MoreLoginError('Không kết nối được SSH ADB; kiểm tra máy rồi Tiếp tục') from None

    def close(self):
        try:
            super().close()
        finally:
            self.client.close()


def close_bridge(state):
    bridge = state.bridge
    state.bridge = None
    if bridge is None:
        return
    try:
        _adb_command('disconnect', bridge.serial, timeout=5)
    except MoreLoginError:
        pass
    finally:
        bridge.close()


def _adb_command(*args, timeout=20):
    try:
        return subprocess.run([str(swarmote_adb_path()), *args], capture_output=True,
                              text=True, errors='replace', timeout=timeout,
                              stdin=subprocess.DEVNULL,
                              **({'creationflags': subprocess.CREATE_NO_WINDOW} if sys.platform == 'win32' else {}))
    except (OSError, subprocess.TimeoutExpired, ToolError):
        raise MoreLoginError('Không kết nối được ADB của máy MoreLogin') from None


def connect_adb(phone_id, state, token, stop, progress=lambda _: None):
    _stopped(stop)
    if state.bridge is not None:
        result = _adb_command('-s', state.bridge.serial, 'get-state', timeout=5)
        if result.returncode == 0 and result.stdout.strip() == 'device':
            check = _adb_command('-s', state.bridge.serial, 'shell', 'getprop', 'ro.build.version.release', timeout=5)
            if check.returncode == 0 and re.fullmatch(r'\d+(?:\.\d+)*', check.stdout.strip()):
                return CloudPhone(state.bridge.serial)
        _adb_command('disconnect', state.bridge.serial, timeout=5)
        state.bridge.close()
        state.bridge = None
    progress('Đang kết nối ADB MoreLogin')
    rows = []
    for page in range(1, 10001):
        data = _post('/api/cloudphone/page', {'pageNo': page, 'pageSize': 100}, token)
        if not isinstance(data, dict) or not isinstance(data.get('dataList'), list):
            raise MoreLoginError('Không đọc được danh sách máy MoreLogin')
        rows = [r for r in data['dataList'] if isinstance(r, dict) and str(r.get('id')) == phone_id]
        if rows or page >= int(data.get('pages', 0)):
            break
    if len(rows) != 1 or rows[0].get('envStatus') != 4 or not rows[0].get('supportAdb'):
        raise MoreLoginError('Máy chưa chạy hoặc không hỗ trợ ADB')
    if not rows[0].get('enableAdb'):
        _stopped(stop)
        _post('/api/cloudphone/updateAdb', {'enableAdb': True, 'ids': [phone_id]}, token)
    rows = []
    for _ in range(15):
        _stopped(stop)
        info = _post('/api/cloudphone/batchAdbInfo', {'envIds': [phone_id]}, token)
        rows = [r for r in info if isinstance(r, dict) and str(r.get('id')) == phone_id] if isinstance(info, list) else []
        if len(rows) == 1 and rows[0].get('adbIp') and rows[0].get('adbPort') and rows[0].get('adbPassword'):
            break
        stop.wait(1)
    if len(rows) != 1:
        raise MoreLoginError('Chưa nhận được thông tin ADB đúng máy')
    item = rows[0]
    if item.get('command'):
        if not isinstance(item.get('adbPassword'), str) or not item['adbPassword']:
            raise MoreLoginError('Thiếu mật khẩu SSH ADB của máy')
        try:
            bridge = SshAdbBridge(item['command'], item['adbPassword'])
        except ImportError:
            raise MoreLoginError('Thiếu thư viện SSH; cài lại dependencies của tool') from None
        code = None
    else:
        bridge = None
    try:
        if bridge is None:
            address = str(ipaddress.ip_address(item['adbIp']))
            port = int(item['adbPort'])
            code = item['adbPassword']
            if not 1 <= port <= 65535 or not isinstance(code, str) or not re.fullmatch(r'[A-Za-z0-9_-]{4,128}', code):
                raise ValueError()
    except (KeyError, ValueError, TypeError):
        raise MoreLoginError('Thông tin ADB của máy không hợp lệ') from None
    if bridge is None:
        bridge = LocalAdbBridge(address, port)
    try:
        _stopped(stop)
        for attempt in range(4):
            _stopped(stop)
            try:
                connected = _adb_command('connect', bridge.serial)
            except MoreLoginError:
                connected = None
            if connected is not None and not connected.returncode and any(s in connected.stdout.lower() for s in ('connected to', 'already connected')):
                break
            if attempt < 3:
                stop.wait(1.5)
        else:
            raise MoreLoginError('ADB chưa kết nối được điện thoại sau 4 lần; kiểm tra máy rồi Tiếp tục')
        _stopped(stop)
        if code is not None:
            auth = _adb_command('-s', bridge.serial, 'shell', code)
            if auth.returncode or 'invalid password' in (auth.stdout + auth.stderr).casefold():
                raise MoreLoginError('Mã kết nối ADB không được chấp nhận')
        check = _adb_command('-s', bridge.serial, 'shell', 'getprop', 'ro.build.version.release')
        if check.returncode or not re.fullmatch(r'\d+(?:\.\d+)*', check.stdout.strip()):
            raise MoreLoginError('Chưa xác minh được ADB của điện thoại')
        state.bridge = bridge
        return CloudPhone(bridge.serial)
    except Exception:
        try:
            _adb_command('disconnect', bridge.serial, timeout=5)
        except MoreLoginError:
            pass
        finally:
            bridge.close()
        raise


def _grant_amazon_notifications(phone, stop):
    """Apply the requested Allow before launch; keep the dialog fallback."""
    _stopped(stop)
    try:
        result = cloud_adb(phone, 'shell', 'pm', 'grant', AMAZON_PACKAGE,
                           'android.permission.POST_NOTIFICATIONS', timeout=6, check=False)
    except ToolError:
        return False
    output = f'{result.stdout or ""} {result.stderr or ""}'.casefold()
    return result.returncode == 0 and not any(
        marker in output for marker in ('exception', 'error', 'permission denied', 'invalid password'))


def prepare_amazon(phone_id, state, token, stop, progress=lambda _: None):
    ensure_amazon_installed(phone_id, state, token, stop, progress)
    phone = connect_adb(phone_id, state, token, stop, progress)
    _stopped(stop)
    _grant_amazon_notifications(phone, stop)
    _stopped(stop)
    progress('Đang mở Amazon Shopping')
    if not amazon_is_foreground(phone):
        if not state.app_launch_sent:
            state.app_launch_sent = True
            _post('/api/cloudphone/app/start', {'id': phone_id, 'packageName': AMAZON_PACKAGE}, token)
        until = time.monotonic() + 45
        while True:
            _stopped(stop)
            # Read the first available screen immediately after launch. The
            # Android dialog may own focus, so don't wait for foreground first.
            try:
                nodes = _nodes(phone, stop=stop, until=until, allow_notification_prompt=True)
                prompt = _notification_allow_button(nodes)
                if prompt:
                    _tap(phone, prompt)
                    continue  # Observe the next screen immediately.
            except MenuReadUnavailable:
                pass
            if amazon_is_foreground(phone):
                break
            if time.monotonic() >= until:
                raise MoreLoginError('Đã gửi mở Amazon nhưng chưa xác nhận màn app; kiểm tra máy rồi Tiếp tục')
            stop.wait(0.3)
    _stopped(stop)
    progress('Đang mở menu Amazon')
    result = open_home_menu(phone, stop=stop, allow_notification_prompt=True)
    if result.get('stage') != 'HOME_MENU_OPEN':
        raise MoreLoginError('Amazon chưa xác nhận menu ba gạch')
    state.menu_ready = True
    return phone.serial
