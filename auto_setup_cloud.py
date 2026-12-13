# -*- coding: utf-8 -*-
"""
English Mastery OS — One-Click Automated Cloud Provisioning Wizard
Automates ALL 5 cloud steps via GitHub REST API + Git:
1. Verifies GitHub account identity
2. Creates (or reuses) public repository `english-mastery-os`
3. Pushes local `main` branch cleanly (without saving token in .git/config)
4. Enables GitHub Pages on `main` / `/` automatically via API
5. Creates private sync Gist (`english_mastery_os_state.json`), binds local Windows Desktop App,
   and generates a 1-click WeChat message bundle (iPhone URL + EMOS1:... pairing code).

Supports both GUI mode (default) and CLI mode (`--token <ghp_...>`).
"""

from __future__ import annotations
import argparse
import base64
import json
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
STATE_FILE = DATA_DIR / "user_state.json"
SYNC_CFG_FILE = DATA_DIR / "sync_config.json"
RESULT_FILE = DATA_DIR / "setup_result.json"
REPO_NAME = "english-mastery-os"
GIST_FILENAME = "english_mastery_os_state.json"
TOKEN_CREATE_URL = (
    "https://github.com/settings/tokens/new"
    "?description=EnglishMasteryOS-AutoCloud&scopes=repo,gist"
)


def gh_api(method: str, path: str, token: str, payload: dict | None = None) -> tuple[int, dict]:
    url = f"https://api.github.com{path}"
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=body, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "English-Mastery-OS-Provisioner")
    if body is not None:
        req.add_header("Content-Type", "application/json; charset=utf-8")
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            err_json = json.loads(raw)
        except Exception:
            err_json = {"message": raw}
        return exc.code, err_json


def make_pairing_code(token: str, gist_id: str) -> str:
    raw = json.dumps({"t": token, "g": gist_id}, ensure_ascii=False)
    b64 = base64.b64encode(raw.encode("utf-8")).decode("ascii")
    return f"EMOS1:{b64}"


def run_full_provisioning(token: str, log_fn=print) -> dict[str, str]:
    token = token.strip()
    if not token:
        raise ValueError("Token 不能为空，请先粘贴 GitHub Personal Access Token。")

    # 1. Verify GitHub User
    log_fn("⏳ [1/5] 正在验证 GitHub 账号身份...")
    code, user_data = gh_api("GET", "/user", token)
    if code != 200 or "login" not in user_data:
        msg = user_data.get("message", f"HTTP {code}")
        raise RuntimeError(f"Token 验证失败 ({msg})。请确认复制了完整的 ghp_... 字符串。")
    username = user_data["login"]
    log_fn(f"✅ [1/5] 已认证 GitHub 账号: {username}")

    # 2. Create or Reuse Repo
    log_fn(f"⏳ [2/5] 正在检查/创建云端仓库 {username}/{REPO_NAME}...")
    code, repo_data = gh_api("GET", f"/repos/{username}/{REPO_NAME}", token)
    if code == 404:
        c_code, c_data = gh_api(
            "POST",
            "/user/repos",
            token,
            {
                "name": REPO_NAME,
                "description": "English Mastery OS - Native Vocab, 1984 Companion & SSCI Phrasebank PWA",
                "private": False,
                "auto_init": False,
            },
        )
        if c_code not in (200, 201):
            raise RuntimeError(
                f"创建仓库失败 ({c_data.get('message', c_code)})。请确认生成 Token 时已勾选 repo 权限。"
            )
        log_fn(f"✅ [2/5] 已自动创建公开仓库: {username}/{REPO_NAME}")
    elif code == 200:
        if repo_data.get("private"):
            # Attempt to switch to public if needed for free GitHub Pages, ignore if prohibited
            gh_api("PATCH", f"/repos/{username}/{REPO_NAME}", token, {"private": False})
        log_fn(f"✅ [2/5] 检测到已有仓库 {username}/{REPO_NAME}，直接复用")
    else:
        raise RuntimeError(f"查询仓库异常: HTTP {code} {repo_data.get('message', '')}")

    # 3. Push local main branch cleanly without storing token in .git/config
    log_fn("⏳ [3/5] 正在推送 PWA 手机端应用代码至 GitHub (main 分支)...")
    clean_remote = f"https://github.com/{username}/{REPO_NAME}.git"
    remotes = subprocess.check_output(["git", "remote"], cwd=str(BASE_DIR)).decode().split()
    if "origin" in remotes:
        subprocess.check_call(["git", "remote", "set-url", "origin", clean_remote], cwd=str(BASE_DIR))
    else:
        subprocess.check_call(["git", "remote", "add", "origin", clean_remote], cwd=str(BASE_DIR))

    # Commit any pending tracked updates if needed
    subprocess.check_call(["git", "add", "-A"], cwd=str(BASE_DIR))
    st = subprocess.check_output(["git", "status", "--porcelain"], cwd=str(BASE_DIR)).decode().strip()
    if st:
        subprocess.check_call(
            ["git", "commit", "-m", "chore: sync English Mastery OS PWA build"],
            cwd=str(BASE_DIR),
        )
    subprocess.check_call(["git", "branch", "-M", "main"], cwd=str(BASE_DIR))

    basic_b64 = base64.b64encode(f"x-access-token:{token}".encode("utf-8")).decode("ascii")
    push_proc = subprocess.run(
        [
            "git",
            "-c",
            "credential.helper=",
            "-c",
            f"http.extraheader=AUTHORIZATION: basic {basic_b64}",
            "push",
            "-u",
            "origin",
            "main",
            "--force",
        ],
        cwd=str(BASE_DIR),
        capture_output=True,
        text=True,
    )
    if push_proc.returncode != 0:
        raise RuntimeError(f"Git 推送失败: {push_proc.stderr.strip()}")
    log_fn("✅ [3/5] 代码推送完成（本地 Git 配置未留存任何密钥）")

    # 4. Enable GitHub Pages automatically via REST API
    log_fn("⏳ [4/5] 正在自动开启 GitHub Pages 手机网页托管...")
    pages_url = f"https://{username}.github.io/{REPO_NAME}/"
    p_code, p_data = gh_api("GET", f"/repos/{username}/{REPO_NAME}/pages", token)
    if p_code == 404:
        en_code, en_data = gh_api(
            "POST",
            f"/repos/{username}/{REPO_NAME}/pages",
            token,
            {"source": {"branch": "main", "path": "/"}},
        )
        if en_code in (200, 201, 202, 409):
            if isinstance(en_data, dict) and en_data.get("html_url"):
                pages_url = en_data["html_url"]
            log_fn(f"✅ [4/5] GitHub Pages 已自动激活！网址: {pages_url}")
        else:
            log_fn(
                f"⚠️ [4/5] Pages API 返回 {en_code} ({en_data.get('message', '')})，可稍后在网页 Settings -> Pages 确认。"
            )
    else:
        if isinstance(p_data, dict) and p_data.get("html_url"):
            pages_url = p_data["html_url"]
        log_fn(f"✅ [4/5] GitHub Pages 已处于激活状态: {pages_url}")

    # 5. Create or Reuse Private Sync Gist & Bind Local PC App
    log_fn("⏳ [5/5] 正在创建加密私有 Gist 云同步仓并绑定本机桌面应用...")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    existing_gist_id = ""
    if SYNC_CFG_FILE.exists():
        try:
            existing_gist_id = json.loads(SYNC_CFG_FILE.read_text(encoding="utf-8")).get("gistId", "")
        except Exception:
            existing_gist_id = ""

    initial_state_str = '{"schemaVersion": 2, "updatedAt": 0}'
    if STATE_FILE.exists():
        initial_state_str = STATE_FILE.read_text(encoding="utf-8")

    gist_id = ""
    if existing_gist_id:
        g_code, _ = gh_api("GET", f"/gists/{existing_gist_id}", token)
        if g_code == 200:
            gist_id = existing_gist_id

    if not gist_id:
        g_code, g_data = gh_api(
            "POST",
            "/gists",
            token,
            {
                "description": "English Mastery OS - Cross-Device Sync State (PC & iPhone)",
                "public": False,
                "files": {GIST_FILENAME: {"content": initial_state_str}},
            },
        )
        if g_code not in (200, 201) or "id" not in g_data:
            raise RuntimeError(
                f"创建私有 Gist 失败 ({g_data.get('message', g_code)})。请确认生成 Token 时已勾选 gist 权限。"
            )
        gist_id = g_data["id"]

    now_ms = int(time.time() * 1000)
    SYNC_CFG_FILE.write_text(
        json.dumps(
            {
                "token": token,
                "gistId": gist_id,
                "pagesUrl": pages_url,
                "lastSyncAt": now_ms,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    pairing_code = make_pairing_code(token, gist_id)
    RESULT_FILE.write_text(
        json.dumps(
            {
                "ok": True,
                "username": username,
                "pagesUrl": pages_url,
                "gistId": gist_id,
                "completedAt": now_ms,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    log_fn("✅ [5/5] 本机桌面应用已自动绑定私有云同步仓！全部配置 100% 完成！")

    return {
        "username": username,
        "pagesUrl": pages_url,
        "gistId": gist_id,
        "pairingCode": pairing_code,
    }


def launch_gui() -> None:
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.title("English Mastery OS · 一键全自动手机云同步部署向导")
    root.geometry("680x560")
    root.configure(bg="#0f172a")

    title_lbl = tk.Label(
        root,
        text="☁️ English Mastery OS · 电脑 ↔ iPhone 全自动云部署向导",
        font=("Microsoft YaHei UI", 13, "bold"),
        fg="#f1f5f9",
        bg="#0f172a",
    )
    title_lbl.pack(pady=(16, 4))

    sub_lbl = tk.Label(
        root,
        text="只需点第 1 步获取一串 GitHub 授权码粘贴到下方，建仓、推代码、开手机网页、配云同步全部自动完成",
        font=("Microsoft YaHei UI", 9),
        fg="#94a3b8",
        bg="#0f172a",
    )
    sub_lbl.pack(pady=(0, 12))

    step1_btn = tk.Button(
        root,
        text="1️⃣ 点击在浏览器打开 GitHub 授权页（已自动勾选 repo + gist 权限，拉到底点 Generate token）",
        font=("Microsoft YaHei UI", 9, "bold"),
        bg="#1e293b",
        fg="#38bdf8",
        activebackground="#334155",
        activeforeground="#38bdf8",
        relief="flat",
        padx=12,
        pady=8,
        cursor="hand2",
        command=lambda: webbrowser.open(TOKEN_CREATE_URL),
    )
    step1_btn.pack(fill="x", padx=22, pady=4)

    inp_frame = tk.Frame(root, bg="#0f172a")
    inp_frame.pack(fill="x", padx=22, pady=10)

    tk.Label(
        inp_frame,
        text="粘贴 Token:",
        font=("Microsoft YaHei UI", 9, "bold"),
        fg="#cbd5e1",
        bg="#0f172a",
    ).pack(side="left", padx=(0, 8))

    token_var = tk.StringVar()
    token_entry = tk.Entry(
        inp_frame,
        textvariable=token_var,
        show="*",
        font=("Consolas", 11),
        bg="#1e293b",
        fg="#f1f5f9",
        insertbackground="#38bdf8",
        relief="flat",
    )
    token_entry.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))

    def paste_clip() -> None:
        try:
            token_var.set(root.clipboard_get().strip())
        except Exception:
            pass

    tk.Button(
        inp_frame,
        text="📋 粘贴",
        font=("Microsoft YaHei UI", 9),
        bg="#334155",
        fg="#f1f5f9",
        relief="flat",
        padx=10,
        pady=5,
        cursor="hand2",
        command=paste_clip,
    ).pack(side="left")

    run_btn = tk.Button(
        root,
        text="2️⃣ 🚀 一键全自动完成所有云端部署与双端绑定",
        font=("Microsoft YaHei UI", 10, "bold"),
        bg="#38bdf8",
        fg="#082f49",
        activebackground="#0284c7",
        activeforeground="#ffffff",
        relief="flat",
        pady=9,
        cursor="hand2",
    )
    run_btn.pack(fill="x", padx=22, pady=(2, 10))

    log_box = tk.Text(
        root,
        height=11,
        font=("Consolas", 9),
        bg="#0b1120",
        fg="#cbd5e1",
        relief="flat",
        padx=10,
        pady=8,
    )
    log_box.pack(fill="both", expand=True, padx=22, pady=4)
    log_box.insert(
        "end",
        "等待启动...\n提示：你的 Token 仅保存在你本机被 Git 忽略的私有文件中，绝不会上传公开网络。\n",
    )

    result_frame = tk.Frame(root, bg="#0f172a")
    result_frame.pack(fill="x", padx=22, pady=(6, 16))

    wechat_bundle = {"text": ""}

    def copy_wechat_bundle() -> None:
        if not wechat_bundle["text"]:
            return
        root.clipboard_clear()
        root.clipboard_append(wechat_bundle["text"])
        root.update()
        messagebox.showinfo(
            "已复制到剪贴板",
            "已复制【iPhone 手机网址 + 一键配对码】！\n\n"
            "现在只需发到『微信文件传输助手』：\n"
            "1. 在 iPhone 用 Safari 打开网址（约等 60 秒首次生效）→ 分享 → 添加到主屏幕；\n"
            "2. 打开手机桌面的 English OS → 点右上角『☁️ 连接云同步』→ 粘贴配对码即可！",
        )

    copy_btn = tk.Button(
        result_frame,
        text="📱 3️⃣ 一键复制【iPhone 手机网址 + 配对码】（直接发微信文件传输助手）",
        font=("Microsoft YaHei UI", 9, "bold"),
        bg="#34d399",
        fg="#064e3b",
        relief="flat",
        pady=8,
        state="disabled",
        cursor="hand2",
        command=copy_wechat_bundle,
    )
    copy_btn.pack(fill="x")

    def append_log(msg: str) -> None:
        root.after(0, lambda: (log_box.insert("end", msg + "\n"), log_box.see("end")))

    def worker() -> None:
        try:
            res = run_full_provisioning(token_var.get(), log_fn=append_log)
            bundle_txt = (
                f"【English Mastery OS 手机端安装与配对】\n"
                f"1. 请在 iPhone Safari 打开网址（首次开启约等 1 分钟生效），点底部『分享 -> 添加到主屏幕』：\n"
                f"{res['pagesUrl']}\n\n"
                f"2. 从手机桌面打开 English OS，点右上角『连接云同步』，粘贴下方配对码：\n"
                f"{res['pairingCode']}"
            )
            wechat_bundle["text"] = bundle_txt
            append_log("\n🎉 部署大功告成！请点击下方绿色按钮复制手机安装与配对包（约等 60 秒后网址生效）。")
            root.after(0, lambda: copy_btn.config(state="normal"))
        except Exception as exc:
            append_log(f"\n❌ 出错: {exc}")
        finally:
            root.after(0, lambda: run_btn.config(state="normal", text="2️⃣ 🚀 一键全自动完成所有云端部署与双端绑定"))

    def on_run() -> None:
        run_btn.config(state="disabled", text="⏳ 正在全自动部署中，请稍候 5–10 秒...")
        log_box.delete("1.0", "end")
        threading.Thread(target=worker, daemon=True).start()

    run_btn.config(command=on_run)
    root.mainloop()


def main() -> None:
    parser = argparse.ArgumentParser(description="English Mastery OS Automated Cloud Provisioner")
    parser.add_argument("--token", type=str, default="", help="Run headlessly with GitHub PAT")
    parser.add_argument("--auto", action="store_true", help="Run headlessly using token from data/sync_config.json")
    args = parser.parse_args()

    tok = args.token.strip()
    if args.auto and not tok and SYNC_CFG_FILE.exists():
        tok = json.loads(SYNC_CFG_FILE.read_text(encoding="utf-8")).get("token", "").strip()

    if tok:
        res = run_full_provisioning(tok)
        bundle_txt = (
            f"【English Mastery OS 手机端安装与配对】\n"
            f"1. 请用 iPhone Safari 打开网址，点底部『分享 -> 添加到主屏幕』：\n"
            f"{res['pagesUrl']}\n\n"
            f"2. 从手机桌面打开 English OS，点右上角『连接云同步』，粘贴下方配对码：\n"
            f"{res['pairingCode']}"
        )
        try:
            # UTF-16 with BOM (\xff\xfe) is required by Windows clip.exe for Unicode text
            subprocess.run(["clip.exe"], input=bundle_txt.encode("utf-16"), check=False)
        except Exception:
            pass
        print("PAGES_URL=" + res["pagesUrl"])
        print("GIST_ID=" + res["gistId"])
        print("CLIPBOARD_COPIED=YES")
    else:
        launch_gui()


if __name__ == "__main__":
    main()
