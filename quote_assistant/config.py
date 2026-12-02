"""Per-machine model settings, loaded from .env.mac (macOS) or .env.linux (Linux).

The OS only picks WHICH env file to read. What that file says (MODEL_PROVIDER,
MODEL_HOST, MODEL) decides which server is used, so a Mac can point at Ollama
on the workstation just by editing .env.mac.
"""
import os
import platform
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent  # project root (this file lives in quote_assistant/)
OS_NAME = platform.system()

ENV_FILES = {"Darwin": ".env.mac", "Linux": ".env.linux"}
ENV_FILE = BASE_DIR / ENV_FILES.get(OS_NAME, ".env")
load_dotenv(ENV_FILE, override=True)

LOCAL_PROVIDERS = ("ollama", "lmstudio")

MODEL_PROVIDER = os.getenv("MODEL_PROVIDER", "").strip().lower() or None
LLM_MODEL_HOST = os.getenv("MODEL_HOST")
LLM_MODEL = os.getenv("MODEL")


def require_local_settings() -> None:
    """Fail loudly if the env file can't support a local model call.

    Called just before a local request rather than at import, so code that never
    calls a model (rules, tests, the API's quote search) still runs without an env file.

    Raises:
        RuntimeError: the env file is missing, or MODEL_PROVIDER / MODEL / MODEL_HOST is
            missing or invalid. The message names the file to fix.
    """
    problems = []
    if not ENV_FILE.exists():
        problems.append(f"{ENV_FILE.name} not found (copy .env.example to {ENV_FILE.name})")
    if MODEL_PROVIDER not in LOCAL_PROVIDERS:
        problems.append(f"MODEL_PROVIDER must be one of {', '.join(LOCAL_PROVIDERS)} (got {MODEL_PROVIDER!r})")
    if not LLM_MODEL:
        problems.append("MODEL is not set")
    if not LLM_MODEL_HOST:
        problems.append("MODEL_HOST is not set")
    if problems:
        raise RuntimeError(f"Model settings in {ENV_FILE}: " + "; ".join(problems))
