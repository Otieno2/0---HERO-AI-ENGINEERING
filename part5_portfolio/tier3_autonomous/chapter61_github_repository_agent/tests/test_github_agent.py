from pathlib import Path
import subprocess

import pytest

from github_agent.core import APPROVAL_PHRASE, apply_patch, inspect_repository, validate_patch_paths


def test_inspection_skips_secrets_and_git(tmp_path):
    repo = tmp_path / "repo"; repo.mkdir(); (repo / ".git").mkdir()
    (repo / "main.py").write_text("print('ok')")
    (repo / ".env").write_text("TOKEN=do-not-read")
    files = inspect_repository(repo)
    assert [x.path for x in files] == ["main.py"]


def test_rejects_path_traversal_and_absolute_paths():
    patch = "--- a/../../outside.py\n+++ b/../../outside.py\n@@ -1 +1 @@\n-a\n+b\n"
    assert any("Unsafe patch path" in x for x in validate_patch_paths(patch))
    absolute = "--- a//tmp/outside.py\n+++ b//tmp/outside.py\n"
    assert validate_patch_paths(absolute)


def test_rejects_secret_target():
    patch = "--- a/.env\n+++ b/.env\n@@ -1 +1 @@\n-a\n+b\n"
    assert any("protected path" in x for x in validate_patch_paths(patch))


def test_apply_requires_explicit_approval(tmp_path):
    repo = tmp_path / "repo"; repo.mkdir()
    subprocess.run(["git", "init", str(repo)], check=True, capture_output=True)
    (repo / "calculator.py").write_text("def add(a,b):\n    return a+b\n")
    subprocess.run(["git", "-C", str(repo), "add", "calculator.py"], check=True)
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-m", "init"], check=True, capture_output=True)
    patch = tmp_path / "p.diff"
    patch.write_text("--- a/calculator.py\n+++ b/calculator.py\n@@ -1,2 +1,2 @@\n def add(a,b):\n-    return a+b\n+    return a-b\n")
    with pytest.raises(PermissionError): apply_patch(repo, patch, "yes")
    assert "return a+b" in (repo / "calculator.py").read_text()
    assert apply_patch(repo, patch, APPROVAL_PHRASE).startswith("Patch applied locally")
