"""Configuration, read from the environment with safe defaults."""

import os
from pathlib import Path


def data_dir() -> Path:
    return Path(os.environ.get("NOTEKIT_DATA_DIR", "data"))


def notes_path() -> Path:
    return data_dir() / "notes.json"


def log_level() -> str:
    return os.environ.get("NOTEKIT_LOG_LEVEL", "INFO").upper()
