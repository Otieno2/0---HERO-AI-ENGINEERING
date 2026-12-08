files = inspect_repository(
    repo_root,
    max_files=80,
    max_total_bytes=250_000,
)
prompt = build_task_prompt(task_description, files)
