#!/usr/bin/env python3
"""
CLI 工具：从其他 skill 发飞书通知或文件给当前活跃用户。

用法：
    python /home/aris/feishu-claude-code/notify.py "消息内容"
    python /home/aris/feishu-claude-code/notify.py --file /path/to/file.txt
    python /home/aris/feishu-claude-code/notify.py --file /path/to/file.txt "附带消息"

从 ~/.feishu-claude/sessions.json 读取最近活跃的 open_id，
使用 feishu-claude-code 的凭证发送卡片消息或文件。
"""

import asyncio
import json
import os
import sys

# 确保能 import 项目内模块
_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _DIR)

# 加载 .env
from dotenv import load_dotenv
load_dotenv(os.path.join(_DIR, ".env"))

import lark_oapi as lark
import bot_config as config
from feishu_client import FeishuClient


def get_active_open_id() -> str | None:
    """优先读环境变量（由 bot 主进程注入），否则回退到 sessions.json 第一个用户。"""
    # bot 主进程在启动 Claude 子进程时注入当前发消息用户的 open_id
    env_id = os.environ.get("FEISHU_SENDER_OPEN_ID", "").strip()
    if env_id:
        return env_id

    path = os.path.expanduser("~/.feishu-claude/sessions.json")
    try:
        with open(path) as f:
            data = json.load(f)
        if data:
            return next(iter(data))
    except Exception as e:
        print(f"[notify] 读取 sessions.json 失败: {e}", file=sys.stderr)
    return None


def build_client():
    return lark.Client.builder() \
        .app_id(config.FEISHU_APP_ID) \
        .app_secret(config.FEISHU_APP_SECRET) \
        .log_level(lark.LogLevel.ERROR) \
        .build()


async def send_message(feishu: FeishuClient, open_id: str, message: str):
    msg_id = await feishu.send_card_to_user(open_id, message, loading=False)
    print(f"[notify] 消息已发送 {msg_id}", flush=True)


async def send_file(feishu: FeishuClient, open_id: str, file_path: str):
    msg_id = await feishu.send_file_to_user(open_id, file_path)
    print(f"[notify] 文件已发送 {msg_id}", flush=True)


async def main(args: list[str]):
    open_id = get_active_open_id()
    if not open_id:
        print("[notify] 未找到活跃用户，无法发送", file=sys.stderr)
        sys.exit(1)

    feishu = FeishuClient(build_client())

    if args and args[0] == "--file":
        if len(args) < 2:
            print("用法: notify.py --file <路径> [消息]", file=sys.stderr)
            sys.exit(1)
        file_path = args[1]
        await send_file(feishu, open_id, file_path)
        if len(args) > 2:
            await send_message(feishu, open_id, " ".join(args[2:]))
    else:
        if not args:
            print("用法: notify.py '消息' 或 notify.py --file <路径>", file=sys.stderr)
            sys.exit(1)
        await send_message(feishu, open_id, " ".join(args))


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
