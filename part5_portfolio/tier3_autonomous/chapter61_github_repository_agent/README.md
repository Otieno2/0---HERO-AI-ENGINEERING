# Chapter 61 — Project 8: Autonomous GitHub repository agent

This implementation is a **local repository assistant**, not a remote GitHub integration. It inspects a bounded set of text files, validates a proposed unified diff, asks Git whether it applies, and requires a separate explicit approval phrase before applying it locally. It never commits, pushes, opens a pull request or runs model-generated shell commands.

```bash
bash ../../../scripts/init_sample_repo.sh
PYTHONPATH=. python -m github_agent.cli inspect sample_repo --max-files 80
PYTHONPATH=. python -m github_agent.cli validate sample_repo sample_patch.diff
python -m pytest -q
```

To apply a reviewed patch locally, use the `apply` subcommand and type the exact phrase `I HAVE REVIEWED THIS PATCH`. Back up the repository first. The patch must pass path validation and `git apply --check`.
