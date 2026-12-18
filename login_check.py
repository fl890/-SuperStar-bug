# -*- coding: utf-8 -*-
"""直连检测：把和学习通 fanyalogin 接口的原始对话打出来，用来定位登录失败原因。

用法（在 D:\\SuperStar 目录下）：
    .venv\\Scripts\\python.exe login_check.py -u 手机号
    （不带 -p 会交互输入密码，不回显、不保存）

结果同时打印到屏幕并写入 login_check_result.txt（不含密码）。
"""
import argparse
import base64
import getpass
import json
import sys

import requests

sys.path.insert(0, ".")

from api.cipher import AESCipher
from api.config import GlobalConst as gc

URL = "https://passport2.chaoxing.com/fanyalogin"
SENSITIVE = {"uname", "password"}


def mask(v):
    v = str(v)
    return v[:3] + "****" + v[-4:] if len(v) >= 8 else "****"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-u", "--username", required=True, help="手机号")
    ap.add_argument("-p", "--password", default=None, help="密码（不填则交互输入）")
    args = ap.parse_args()

    password = args.password
    if not password:
        password = getpass.getpass("密码（输入不回显）: ")

    print(f"手机号: {mask(args.username)}")
    print(f"密码长度: {len(password)}  含空格: {' ' in password}  "
          f"含非 ASCII: {any(ord(c) > 127 for c in password)}")

    cipher = AESCipher()
    data = {
        "fid": "-1",
        "uname": cipher.encrypt(args.username),
        "password": cipher.encrypt(password),
        "refer": "https%3A%2F%2Fi.chaoxing.com",
        "t": True,
        "forbidotherlogin": 0,
        "validate": "",
        "doubleFactorLogin": 0,
        "independentId": 0,
    }

    s = requests.Session()
    s.headers.update(gc.HEADERS)
    resp = s.post(URL, data=data, timeout=20)

    lines = []
    lines.append(f"HTTP {resp.status_code}  Content-Type: {resp.headers.get('Content-Type')}")
    try:
        j = resp.json()
        lines.append("返回 JSON 的字段: " + ", ".join(j.keys()))
        for k, v in j.items():
            if k in SENSITIVE:
                v = "****"
            lines.append(f"  {k} = {v}")
        lines.append("")
        lines.append(f"status      = {j.get('status')}")
        lines.append(f"msg         = {j.get('msg')}")
        lines.append(f"msg2        = {j.get('msg2')}")
        for flag in ("containTwoFactorLogin", "twoFactorLoginUrl", "twoFactorLoginPhone"):
            if flag in j:
                lines.append(f"{flag} = {j.get(flag)}")
    except Exception:
        lines.append("返回不是 JSON，前 500 字：")
        lines.append(resp.text[:500])

    cookie_names = sorted({c.name for c in s.cookies})
    lines.append("")
    lines.append("响应下发的 cookie: " + (", ".join(cookie_names) or "（无）"))
    lines.append(f"拿到 _uid: {'_uid' in cookie_names}")

    if "_uid" in cookie_names and str(resp.json().get("status")).lower() == "true":
        lines.append("")
        lines.append(">>> 结论：这组账号密码在接口层是能登录的。")
        lines.append(">>> 若脚本仍失败，多半是交互输入时密码打错了（全角/大小写/空格）。")
    else:
        lines.append("")
        lines.append(">>> 结论：接口层拒绝了这组凭据（和浏览器结果不一致，见下方说明）。")

    out = "\n".join(lines)
    print()
    print(out)
    with open("login_check_result.txt", "w", encoding="utf-8") as f:
        f.write(out + "\n")


if __name__ == "__main__":
    main()
