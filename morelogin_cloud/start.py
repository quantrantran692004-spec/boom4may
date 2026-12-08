"""Start MoreLogin phones while respecting the batch's running-phone limit."""
import threading
import time

from .cloud import MoreLoginError, list_cloud_phones
from .create import _post


class StartCoordinator:
    def __init__(self, states, limit, token):
        self.states = states
        self.limit = limit
        self.token = token
        self.automatic = set()
        self.names = {}
        self.lock = threading.Lock()

    def register(self, indices, *, manual=False, names=None):
        with self.lock:
            if names is not None:
                self.names.update(names)
            if manual:
                self.automatic.difference_update(indices)
            else:
                self.automatic.update(indices)

    def start(self, index, name, stop, progress=lambda _: None, *, on_open=None):
        state = self.states[index]
        if not state.complete or not state.phone_id:
            raise MoreLoginError('Profile chưa xác nhận tạo xong')
        queued = False
        notified = False

        def watch_viewer():
            nonlocal notified
            if notified or on_open is None:
                return
            notified = True
            try:
                on_open()
            except Exception:
                pass  # Window placement must never prevent the phone from starting.

        while not stop.is_set():
            with self.lock:
                phones = list_cloud_phones(self.token)
                by_id = {phone.id: phone for phone in phones}
                current = by_id.get(state.phone_id)
                if current is None or current.name != name:
                    raise MoreLoginError('Không xác nhận được đúng Profile MoreLogin')
                if current.status == 4:
                    state.start_confirmed = True
                    watch_viewer()
                    return
                if current.status == 3:
                    state.start_sent = True
                    watch_viewer()
                    should_wait = True
                elif current.status == 2:
                    if state.start_sent:
                        raise MoreLoginError('Đã gửi Start nhưng máy chưa chạy; kiểm tra MoreLogin trước khi Tiếp tục')
                    def occupies(i):
                        other = self.states[i]
                        observed = by_id.get(other.phone_id)
                        if observed is None and not other.phone_id and i in self.names:
                            found = [p for p in phones if p.name == self.names[i]]
                            if len(found) > 1:
                                raise MoreLoginError('Có nhiều Profile trùng tên trong mẻ')
                            observed = found[0] if found else None
                        return ((observed is not None and observed.status in {3, 4}) or
                                (other.start_sent and not other.start_confirmed))
                    occupied = sum(1 for i in self.automatic if i != index and occupies(i))
                    should_wait = index in self.automatic and occupied >= self.limit
                    if not should_wait:
                        if stop.is_set():
                            raise MoreLoginError('Đã dừng trước Start')
                        progress('Đang gửi Start')
                        watch_viewer()
                        if stop.is_set():
                            raise MoreLoginError('Đã dừng trước Start')
                        state.start_sent = True
                        _post('/api/cloudphone/powerOn', {'id': state.phone_id, 'headless': False}, self.token)
                        should_wait = True
                else:
                    raise MoreLoginError('Profile chưa ở trạng thái có thể Start; kiểm tra MoreLogin')
            if state.start_sent:
                progress('Đã gửi Start · chờ máy chạy')
                break
            if not queued:
                progress('Đang chờ máy Running khác tắt')
                queued = True
            stop.wait(2)
        else:
            raise MoreLoginError('Đã dừng trước Start')
        deadline = time.monotonic() + 180
        while not stop.is_set() and time.monotonic() < deadline:
            matches = [p for p in list_cloud_phones(self.token) if p.id == state.phone_id]
            if len(matches) != 1 or matches[0].name != name:
                raise MoreLoginError('Không xác nhận được đúng Profile sau Start')
            if matches[0].status == 4:
                state.start_confirmed = True
                return
            if matches[0].status not in {2, 3}:
                raise MoreLoginError('MoreLogin chưa xác nhận máy đang chạy')
            stop.wait(1)
        if stop.is_set():
            raise MoreLoginError('Đã dừng chờ máy chạy; Start có thể vẫn đang xử lý')
        raise MoreLoginError('Đã gửi Start nhưng chưa xác nhận máy chạy; kiểm tra MoreLogin')
