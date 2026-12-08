from __future__ import annotations

import json
import random
from pathlib import Path

REQUIRED_FIELDS = {"instruction", "input", "output", "group_id"}


def load_jsonl(path: Path) -> list[dict]:
    rows = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON on line {line_no}: {exc.msg}") from exc
        missing = REQUIRED_FIELDS - row.keys()
        if missing:
            raise ValueError(f"Line {line_no} is missing: {', '.join(sorted(missing))}")
        if not all(isinstance(row[k], str) and row[k].strip() for k in REQUIRED_FIELDS):
            raise ValueError(f"Line {line_no} contains an empty or non-string required field")
        rows.append({k: row[k].strip() for k in REQUIRED_FIELDS})
    return rows


def deduplicate(rows: list[dict]) -> list[dict]:
    seen = set(); result = []
    for row in rows:
        key = tuple(row[k] for k in ("instruction", "input", "output", "group_id"))
        if key not in seen:
            result.append(row); seen.add(key)
    return result


def split_by_group(rows: list[dict], validation_fraction: float = 0.2, seed: int = 42) -> tuple[list[dict], list[dict]]:
    if not 0 < validation_fraction < 1:
        raise ValueError("validation_fraction must be between 0 and 1")
    groups = sorted({row["group_id"] for row in rows})
    if len(groups) < 2:
        raise ValueError("At least two distinct group_id values are required for a group split")
    shuffled = groups[:]
    random.Random(seed).shuffle(shuffled)
    n_validation = min(len(groups) - 1, max(1, round(len(groups) * validation_fraction)))
    validation_groups = set(shuffled[:n_validation])
    train = [row for row in rows if row["group_id"] not in validation_groups]
    validation = [row for row in rows if row["group_id"] in validation_groups]
    assert {x["group_id"] for x in train}.isdisjoint({x["group_id"] for x in validation})
    return train, validation


def write_jsonl(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def format_example(row: dict) -> tuple[str, str]:
    prompt = f"Instruction:\n{row['instruction']}\n\nInput:\n{row['input']}\n\nResponse:\n"
    return prompt, row["output"]
