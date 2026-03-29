import os
import shutil
from dotenv import load_dotenv

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_SHARED_DOTENV = os.path.join(_BASE_DIR, ".env.shared")
_INSTANCE_DOTENV = os.environ.get("DOTENV_PATH") or os.path.join(_BASE_DIR, ".env")

# 先加载共享配置，再加载实例配置。实例配置可覆盖共享配置。
load_dotenv(dotenv_path=_SHARED_DOTENV, override=True)
load_dotenv(dotenv_path=_INSTANCE_DOTENV, override=True)

FEISHU_APP_ID = os.environ["FEISHU_APP_ID"]
FEISHU_APP_SECRET = os.environ["FEISHU_APP_SECRET"]

CLAUDE_CLI = os.getenv("CLAUDE_CLI_PATH") or shutil.which("claude") or "claude"

DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "claude-sonnet-4-6")
DEFAULT_CWD = os.path.expanduser(os.getenv("DEFAULT_CWD", "~"))
PERMISSION_MODE = os.getenv("PERMISSION_MODE", "bypassPermissions")
ANTHROPIC_BASE_URL = (os.getenv("ANTHROPIC_BASE_URL") or "https://api.anthropic.com").rstrip("/")
ANTHROPIC_AUTH_TOKEN = os.getenv("ANTHROPIC_AUTH_TOKEN", "").strip()

SESSIONS_DIR = os.path.expanduser("~/.feishu-claude")

# 流式卡片更新：每积累多少字符推送一次
STREAM_CHUNK_SIZE = int(os.getenv("STREAM_CHUNK_SIZE", "20"))
