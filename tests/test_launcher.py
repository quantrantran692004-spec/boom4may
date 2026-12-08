import unittest
import os
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

from amazon_android import launcher


class LauncherTests(unittest.TestCase):
    def test_desktop_imports_when_taskbar_starts_outside_project(self):
        env = os.environ.copy()
        env.pop('PYTHONPATH', None)
        result = subprocess.run([sys.executable, '-c', 'import amazon_android.desktop'],
                                cwd=Path(sys.executable).parent, env=env,
                                capture_output=True, text=True, timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_standard_shortcut_uses_project_runtime_with_installed_ocr(self):
        with patch.object(Path, "is_file", return_value=True), \
             patch.object(launcher.sys, "executable", "C:/other/pythonw.exe"), \
             patch.object(launcher.subprocess, "Popen") as launch:
            launcher.main()
        command = launch.call_args.args[0]
        self.assertEqual(Path(command[0]).parent.name, "Scripts")
        self.assertEqual(Path(command[0]).parent.parent.name, ".venv")
        self.assertEqual(command[1:], ["-m", "amazon_android.desktop"])

    def test_runtime_does_not_relaunch_itself_or_reset_existing_session(self):
        runtime = Path(launcher.__file__).resolve().parent.parent / ".venv" / "Scripts" / "pythonw.exe"
        with patch.object(Path, "is_file", return_value=True), \
             patch.object(launcher.sys, "executable", str(runtime)), \
             patch("amazon_android.desktop.main") as desktop, \
             patch.object(launcher.subprocess, "Popen") as launch:
            launcher.main()
        desktop.assert_called_once()
        launch.assert_not_called()
