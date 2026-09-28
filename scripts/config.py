import os
from typing import Dict, Any

def load_env(env_path: str = ".env") -> None:
    """Lightweight .env loader without third-party dependencies."""
    if not os.path.exists(env_path):
        return
    try:
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, val = line.split("=", 1)
                key = key.strip()
                val = val.strip().strip("'\"")
                if key and key not in os.environ:
                    os.environ[key] = val
    except Exception:
        pass

# Initialize environment variables safely
load_env()

def get_provider_credentials() -> Dict[str, Any]:
    """
    Returns available API credentials detected in the system environment.
    All credentials are read purely from environment variables.
    """
    return {
        "deepseek_api_key": os.environ.get("DEEPSEEK_API_KEY"),
        "nvidia_api_key": os.environ.get("NVIDIA_API_KEY"),
        "cloudflare_token": os.environ.get("CLOUDFLARE_API_TOKEN"),
        "cloudflare_account_id": os.environ.get("CLOUDFLARE_ACCOUNT_ID"),
        "gemini_api_key": os.environ.get("GEMINI_API_KEY"),
        "openai_api_key": os.environ.get("OPENAI_API_KEY"),
        "anthropic_api_key": os.environ.get("ANTHROPIC_API_KEY"),
        "use_opencode": os.environ.get("USE_OPENCODE_CLI", "true").lower() in ("true", "1", "yes")
    }
