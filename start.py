# -*- coding: utf-8 -*-
"""
English Mastery OS — Local Persistent Workbench Server
Usage:
    python start.py
Opens http://127.0.0.1:8765/index.html and persists user progress & local sync config to data/ (git-ignored).
"""

from __future__ import annotations
import http.server
import json
import os
import socketserver
import sys
import threading
import webbrowser
from pathlib import Path

if sys.stdout is None:
    sys.stdout = open(os.devnull, "w", encoding="utf-8")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w", encoding="utf-8")

PORT = 8765
BASE_DIR = Path(__file__).resolve().parent
STATE_FILE = BASE_DIR / "data" / "user_state.json"
SYNC_CFG_FILE = BASE_DIR / "data" / "sync_config.json"


class WorkbenchHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def log_message(self, fmt: str, *args) -> None:
        pass

    def _send_json(self, code: int, payload: str | bytes) -> None:
        body = payload.encode("utf-8") if isinstance(payload, str) else payload
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        clean_path = self.path.split("?", 1)[0]
        if clean_path == "/api/state":
            STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
            data = STATE_FILE.read_text(encoding="utf-8") if STATE_FILE.exists() else "{}"
            self._send_json(200, data)
            return
        if clean_path == "/api/sync-config":
            SYNC_CFG_FILE.parent.mkdir(parents=True, exist_ok=True)
            data = SYNC_CFG_FILE.read_text(encoding="utf-8") if SYNC_CFG_FILE.exists() else "{}"
            self._send_json(200, data)
            return
        if clean_path in ("/", "/workbench.html"):
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self) -> None:
        clean_path = self.path.split("?", 1)[0]
        if clean_path in ("/api/state", "/api/sync-config"):
            target = STATE_FILE if clean_path == "/api/state" else SYNC_CFG_FILE
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length).decode("utf-8")
            try:
                parsed = json.loads(raw)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(
                    json.dumps(parsed, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
                self._send_json(200, b'{"ok":true}')
            except Exception as exc:
                self._send_json(400, json.dumps({"ok": False, "error": str(exc)}))
            return
        self.send_response(404)
        self.end_headers()


def main() -> None:
    url = f"http://127.0.0.1:{PORT}/index.html"
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), WorkbenchHandler) as httpd:
        print("====================================================")
        print(" English Mastery OS · 本地与云同步工作台已启动")
        print(f" 访问地址: {url}")
        print(f" 本地状态文件: {STATE_FILE}")
        print(" 按 Ctrl+C 停止服务")
        print("====================================================")
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n已安全保存并退出工作台。")


if __name__ == "__main__":
    main()
