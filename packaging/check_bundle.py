"""Verify a portable ZIP with its enclosed Python runtime."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def verify(root):
    manifest = json.loads((root / 'MANIFEST.json').read_text(encoding='utf-8'))
    for name, expected in manifest.items():
        path = (root / name).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            raise RuntimeError('Missing package file: ' + name)
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise RuntimeError('Damaged package file: ' + name)
    print('Package verified:', len(manifest), 'files', flush=True)


def check_runtime(root):
    code = '''
import tkinter, customtkinter, psutil, pywinauto, win32api, pythoncom
import onnxruntime, uiautomator2, PIL
from rapidocr import RapidOCR
from playwright.sync_api import sync_playwright
from amazon_android.otp import browser_launch_options
import amazon_android.desktop
engine = RapidOCR()
with sync_playwright() as p:
    with p.chromium.launch(**browser_launch_options('chrome'), headless=True) as browser:
        page = browser.new_page()
        page.set_content('<title>offline-check</title>')
        assert page.title() == 'offline-check'
print('Python, GUI, OCR models, UiAutomator2 and browser: OK')
'''
    subprocess.run([str(root / 'runtime/python.exe'), '-s', '-c', code], cwd=root, check=True)


def main():
    verify(ROOT)
    check_runtime(ROOT)
    print('Portable bundle ready. Open MO_TOOL.bat after installing Swarmote separately.', flush=True)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print('CHECK FAILED:', error, flush=True)
        sys.exit(1)
