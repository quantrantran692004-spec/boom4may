"""Show and tile only the MoreLogin viewer belonging to a started profile."""
import re
import threading

import psutil


def show_phone_window(name, stop, timeout=210):
    if not re.fullmatch(r'q\d+', name, re.IGNORECASE):
        return False
    import win32gui
    import win32process
    from amazon_android.phone_window_layout import arrange_on_open

    import time
    deadline = time.monotonic() + timeout
    while not stop.is_set() and time.monotonic() < deadline:
        matches = []

        def collect(handle, _):
            if win32gui.GetWindowText(handle).casefold() != name.casefold():
                return
            try:
                pid = win32process.GetWindowThreadProcessId(handle)[1]
                process = psutil.Process(pid)
                if process.name().casefold() == 'morelogin.exe':
                    matches.append((handle, process.exe()))
            except (psutil.Error, OSError):
                pass

        win32gui.EnumWindows(collect, None)
        if len(matches) == 1:
            arrange_on_open(*matches[0], morelogin=True)
            return True
        stop.wait(0.5)
    return False


def show_phone_window_async(name, stop):
    def run():
        try:
            show_phone_window(name, stop)
        except Exception:
            # Window placement must not interrupt the phone's actual workflow.
            pass
    threading.Thread(target=run, daemon=True).start()
