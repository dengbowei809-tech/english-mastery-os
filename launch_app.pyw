# -*- coding: utf-8 -*-
"""
English Mastery OS — Desktop Application Launcher (Zero Console Window)
Launched via pythonw.exe from the Windows Desktop shortcut.
- Reuses existing local server on 127.0.0.1:8765 if already running;
- Otherwise starts the local persistence server in the background;
- Opens the workbench in a frameless native-style Windows App window (Edge/Chrome --app mode).
"""

from __future__ import annotations
import os
import shutil
import socketserver
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

# Guard against pythonw.exe setting sys.stdout / sys.stderr to None on Windows
if sys.stdout is None:
    sys.stdout = open(os.devnull, "w", encoding="utf-8")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w", encoding="utf-8")

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from start import PORT, WorkbenchHandler  # noqa: E402


class ThreadingWorkbenchServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def is_our_server_running(port: int) -> bool:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/sync-config", timeout=0.45) as resp:
            return resp.status == 200
    except Exception:
        return False


def find_app_browser() -> str | None:
    candidates = [
        shutil.which("msedge"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("chrome"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return None


def open_native_app_window(url: str) -> None:
    browser_exe = find_app_browser()
    if browser_exe:
        try:
            subprocess.Popen(
                [
                    browser_exe,
                    f"--app={url}",
                    "--window-size=1240,840",
                ],
                close_fds=True,
            )
            return
        except Exception:
            pass
    webbrowser.open(url)


def main() -> None:
    target_port = PORT
    if is_our_server_running(target_port):
        open_native_app_window(f"http://127.0.0.1:{target_port}/index.html")
        return

    try:
        httpd = ThreadingWorkbenchServer(("127.0.0.1", target_port), WorkbenchHandler)
    except OSError:
        # Port 8765 taken by another program; bind any free local port
        httpd = ThreadingWorkbenchServer(("127.0.0.1", 0), WorkbenchHandler)
        target_port = httpd.server_address[1]

    url = f"http://127.0.0.1:{target_port}/index.html"
    threading.Timer(0.25, lambda: open_native_app_window(url)).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
