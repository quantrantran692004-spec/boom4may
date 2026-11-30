"""Build a portable Windows x64 ZIP from committed project files."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    if subprocess.check_output(
            ['git', 'status', '--porcelain'], cwd=ROOT).strip():
        raise RuntimeError('Commit project changes before building the portable ZIP')
    commit = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    name = 'SwarmoteTool-Portable-Windows-x64-' + time.strftime('%Y%m%d-%H%M%S')
    output = ROOT / 'dist'
    stage = output / name
    stage.mkdir(parents=True)
    # Only committed project files are portable; local launchers and session data stay out.
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT)
    for raw in tracked.split(b'\0'):
        if not raw:
            continue
        relative = Path(os.fsdecode(raw))
        source = ROOT / relative
        if source.is_symlink() or not source.is_file():
            raise RuntimeError('Unsupported tracked file: ' + str(relative))
        destination = stage / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    (stage / 'SOURCE_COMMIT.txt').write_text(commit + '\n', encoding='ascii')
    base = Path(sys.base_prefix)
    runtime = stage / 'runtime'
    runtime.mkdir()
    for filename in ('python.exe', 'pythonw.exe', 'python3.dll', 'python312.dll', 'vcruntime140.dll', 'vcruntime140_1.dll', 'LICENSE.txt'):
        shutil.copy2(base / filename, runtime / filename)
    for folder in ('DLLs', 'Lib', 'tcl'):
        shutil.copytree(base / folder, runtime / folder,
                        ignore=shutil.ignore_patterns('site-packages', '__pycache__'))
    site = runtime / 'Lib/site-packages'
    shutil.copytree(ROOT / '.venv/Lib/site-packages', site,
                    ignore=shutil.ignore_patterns('__pycache__', '__editable__*'))
    (runtime / 'Lib/sitecustomize.py').write_text('''from pathlib import Path
import os, sys
root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
os.environ['PLAYWRIGHT_BROWSERS_PATH'] = str(root / 'browsers')
browser = next((root / 'browsers').glob('chromium-*/chrome-win64/chrome.exe'), None)
if browser:
    os.environ['SWARMOTE_BUNDLED_BROWSER'] = str(browser)
''', encoding='utf-8')
    # Use exactly the Chromium revision requested by this installed Playwright.
    browser_spec = json.loads((site / 'playwright/driver/package/browsers.json').read_text())
    revision = next(b['revision'] for b in browser_spec['browsers'] if b['name'] == 'chromium')
    browser_name = 'chromium-' + revision
    browser_source = ROOT / '.test_tmp/bundle-browsers' / browser_name
    if not browser_source.is_dir():
        browser_source = Path(os.environ['LOCALAPPDATA']) / 'ms-playwright' / browser_name
    shutil.copytree(browser_source, stage / 'browsers' / browser_name)
    shutil.copy2(ROOT / 'packaging/check_bundle.py', stage / 'check_bundle.py')
    (stage / 'KIEM_TRA.bat').write_text('@echo off\ncd /d "%~dp0"\nset PYTHONHOME=\nset PYTHONPATH=\n"%~dp0runtime\\python.exe" -s "%~dp0check_bundle.py"\npause\n', encoding='ascii')
    (stage / 'MO_TOOL.bat').write_text('@echo off\ncd /d "%~dp0"\nset PYTHONHOME=\nset PYTHONPATH=\nstart "" "%~dp0runtime\\pythonw.exe" -s -m amazon_android.desktop\n', encoding='ascii')
    (stage / 'DOC_TRUOC.txt').write_text('''SWARMOTE TOOL - WINDOWS 11 x64 (khuyen nghi)
1. Giai nen TOAN BO ZIP vao thu muc tren o dia. Khong chay trong cua so ZIP.
2. Tu cai Swarmote tren may nhan va dang nhap tai khoan cua ban.
3. Chay MO_TOOL.bat ngay trong thu muc vua giai nen.
4. Neu can, chay KIEM_TRA.bat de kiem tra file, Python, OCR va browser.
Can Internet, quyen cloud phone/Profile va proxy/du lieu dau vao cua ban.
Khong kem tai khoan, cookie, OTP, session dang nhap hoac profile tu may nguon.
Python, OCR, UiAutomator2 va Chromium da kem san; khong can pip.
Runtime duoc kiem tra import, OCR va trinh duyet offline khi dong goi.
Chua kiem thu tren Windows sach/12 dien thoai that. Dong goi khong sua loi luong.
''', encoding='utf-8')
    versions = subprocess.check_output([sys.executable, '-m', 'pip', 'list', '--format=json'], text=True)
    (stage / 'RUNTIME_VERSIONS.json').write_text(versions, encoding='utf-8')
    files = sorted(p for p in stage.rglob('*') if p.is_file())
    manifest = {p.relative_to(stage).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    (stage / 'MANIFEST.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print('Built folder:', stage, flush=True)
    env = dict(os.environ)
    env.pop('PYTHONHOME', None)
    env.pop('PYTHONPATH', None)
    subprocess.run([str(runtime / 'python.exe'), '-s', str(stage / 'check_bundle.py')], cwd=stage, env=env, check=True)
    archive = output / (name + '.zip')
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as bundle:
        for path in stage.rglob('*'):
            if path.is_file() and '__pycache__' not in path.parts:
                bundle.write(path, Path(name) / path.relative_to(stage))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix('.zip.sha256').write_text(digest + '  ' + archive.name + '\n')
    print('ZIP:', archive, 'bytes:', archive.stat().st_size, 'SHA256:', digest, flush=True)


if __name__ == '__main__':
    main()
