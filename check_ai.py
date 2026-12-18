# -*- coding: utf-8 -*-
"""检测 config.ini 的大模型配置到底生不生效：先看配置，再真发一次请求。

用法（在 D:\\SuperStar 目录下）：
    .venv\\Scripts\\python.exe check_ai.py
结果同时打印并写入 check_ai_result.txt（key 会打码，不写全）。
"""
import configparser
import json
import sys
import time

import requests

sys.path.insert(0, ".")
sys.path.insert(0, r"D:\SuperStar")

CFG = "config.ini"
out = []


def say(s=""):
    print(s)
    out.append(s)


def mask(v):
    v = (v or "").strip()
    if not v:
        return "（空）"
    return f"{v[:6]}...{v[-4:]}（长度 {len(v)}）"


def main():
    cfg = configparser.ConfigParser()
    cfg.read(CFG, encoding="utf8")
    if not cfg.has_section("tiku"):
        say("❌ config.ini 里没有 [tiku] 段")
        return

    t = dict(cfg["tiku"])
    provider = (t.get("provider") or "").strip()
    endpoint = (t.get("endpoint") or "").strip()
    key = (t.get("key") or "").strip()
    model = (t.get("model") or "").strip()
    submit = (t.get("submit") or "").strip()
    cover = (t.get("cover_rate") or "").strip()

    say("=" * 60)
    say("一、配置现状")
    say("=" * 60)
    say(f"provider      = {provider!r}")
    say(f"endpoint      = {endpoint!r}")
    say(f"model         = {model!r}")
    say(f"key           = {mask(key)}")
    say(f"submit        = {submit!r}   cover_rate = {cover!r}")

    providers = [p.strip() for p in provider.split(",") if p.strip()]
    ai_like = [p for p in providers if p in ("AI", "SiliconFlow")]

    say()
    say("=" * 60)
    say("二、结论")
    say("=" * 60)
    if not providers:
        say("❌ provider 为空 → 题库功能会被整体禁用，AI 不会生效")
        return
    if not ai_like:
        say(f"❌ AI 不会生效：provider={provider}，没有 AI / SiliconFlow")
        say("   → 把 provider 改成 AI（或用 AI,TikuYanxi 这样的回退链）")
        return
    if not key:
        say("❌ key 为空 → AI 一定失败")
        return
    if not endpoint:
        say("❌ endpoint 为空 → AI 一定失败")
        return

    say(f"✅ 配置项齐了（provider={provider}），下面真发一次请求验证。")

    base = endpoint.rstrip("/")
    url = base if base.endswith("/chat/completions") else base + "/chat/completions"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": "1+1=? 只回答数字"}],
        "max_tokens": 16,
    }
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

    say()
    say("=" * 60)
    say("三、真实请求")
    say("=" * 60)
    say(f"POST {url}")
    t0 = time.time()
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=30)
        cost = time.time() - t0
        say(f"HTTP {r.status_code}   耗时 {cost:.2f}s")
        body = r.text or ""
        if r.status_code == 200:
            try:
                j = r.json()
                content = j["choices"][0]["message"]["content"]
                usage = j.get("usage", {})
                say(f"✅ 模型回复：{content!r}")
                say(f"   token 用量：{usage}")
                say()
                say(">>> 结论：AI 配置生效，能正常答题。")
            except Exception as e:
                say(f"⚠️ 返回 200 但解析失败：{e}")
                say("原文：" + body[:400])
        else:
            say("❌ 请求被拒，返回内容前 400 字：")
            say(body[:400])
            say()
            say(">>> 常见原因：")
            if r.status_code == 401:
                say("   401 = key 无效 / 不是这家供应商的 key / endpoint 不是这家")
            elif r.status_code == 404:
                say("   404 = endpoint 路径不对（多半少了或多了 /v1），或模型名不存在")
            elif r.status_code == 400:
                say("   400 = 参数或模型名不对（model 名要照供应商文档写）")
            elif r.status_code == 429:
                say("   429 = 限流/额度用尽")
    except requests.exceptions.ConnectionError as e:
        say(f"❌ 连不上 {url}")
        say(f"   {e}")
    except Exception as e:
        say(f"❌ 请求异常：{type(e).__name__}: {e}")

    say()
    say("=" * 60)
    say("四、项目自己的检查（main.py 启动时用的就是它）")
    say("=" * 60)
    try:
        from api.answer import Tiku

        tk = Tiku()
        tk.config_set(tk._get_conf())
        tk = tk.get_tiku_from_config()
        tk.init_tiku()
        ok = tk.check_llm_connection()
        say(f"check_llm_connection() = {ok}")
        if not ok:
            say("（详细异常见上方日志 / 第三节的 HTTP 返回）")
    except Exception as e:
        say(f"项目检查本身抛异常：{type(e).__name__}: {e}")

    with open("check_ai_result.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
