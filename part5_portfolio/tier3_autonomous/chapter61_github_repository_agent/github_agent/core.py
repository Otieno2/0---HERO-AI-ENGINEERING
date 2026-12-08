from __future__ import annotations

import hashlib
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

ALLOWED_SUFFIXES = {".py", ".md", ".txt", ".toml", ".json", ".yaml", ".yml", ".js", ".ts", ".html", ".css", ".sh"}
DENIED_NAMES = {".env", ".env.local", "credentials.json", "id_rsa", "id_ed25519", "secrets.json"}
DENIED_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".idea", ".pytest_cache"}
APPROVAL_PHRASE = "I HAVE REVIEWED THIS PATCH"


@dataclass(frozen=True)
class RepositoryFile:
    path: str
    size: int
    sha256: str
    text: str


def inspect_repository(repo_root: Path, max_files: int = 80, max_total_bytes: int = 250_000) -> list[RepositoryFile]:
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise ValueError("Repository root must be an existing directory")
    records = []
    total = 0
    for path in sorted(root.rglob("*")):
        if len(records) >= max_files or total >= max_total_bytes:
            break
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(root)
        if any(part in DENIED_DIRS for part in relative.parts) or path.name.casefold() in DENIED_NAMES:
            continue
        if path.suffix.casefold() not in ALLOWED_SUFFIXES:
            continue
        size = path.stat().st_size
        if size > 50_000 or total + size > max_total_bytes:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        records.append(RepositoryFile(relative.as_posix(), size,
                                      hashlib.sha256(content.encode()).hexdigest(), content))
        total += size
    return records


def validate_patch_paths(patch_text: str) -> list[str]:
    errors = []
    if "GIT binary patch" in patch_text or "Binary files " in patch_text:
        errors.append("Binary patches are not allowed")
    for line in patch_text.splitlines():
        if not line.startswith("+++ ") and not line.startswith("--- "):
            continue
        raw = line[4:].split("\t", 1)[0].strip()
        if raw in {"/dev/null", "dev/null"}:
            continue
        if raw.startswith("a/") or raw.startswith("b/"):
            raw = raw[2:]
        path = PurePosixPath(raw)
        if path.is_absolute() or ".." in path.parts or not path.parts:
            errors.append(f"Unsafe patch path: {raw}")
            continue
        if any(part in DENIED_DIRS for part in path.parts) or path.name.casefold() in DENIED_NAMES:
            errors.append(f"Patch targets a protected path: {raw}")
        if path.suffix.casefold() not in ALLOWED_SUFFIXES:
            errors.append(f"Patch file type is not allowed: {raw}")
    return errors


def _git(repo_root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(Path(repo_root).resolve()), *args],
                          capture_output=True, text=True, timeout=15, check=False,
                          env={"PATH": os.environ.get("PATH", ""), "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0"})


def check_patch(repo_root: Path, patch_path: Path) -> tuple[bool, str]:
    text = Path(patch_path).read_text(encoding="utf-8")
    errors = validate_patch_paths(text)
    if errors:
        return False, "\n".join(errors)
    result = _git(repo_root, "apply", "--check", str(Path(patch_path).resolve()))
    detail = (result.stdout + result.stderr).strip()
    return result.returncode == 0, detail or ("Patch can be applied" if result.returncode == 0 else "git apply --check failed")


def apply_patch(repo_root: Path, patch_path: Path, confirmation: str) -> str:
    if confirmation != APPROVAL_PHRASE:
        raise PermissionError(f"Enter the exact approval phrase: {APPROVAL_PHRASE}")
    ok, detail = check_patch(repo_root, patch_path)
    if not ok:
        raise ValueError(f"Patch did not pass validation: {detail}")
    result = _git(repo_root, "apply", str(Path(patch_path).resolve()))
    if result.returncode != 0:
        raise RuntimeError((result.stdout + result.stderr).strip())
    return "Patch applied locally. No commit, push or pull request was created."
