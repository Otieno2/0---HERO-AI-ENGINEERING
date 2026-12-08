from __future__ import annotations

import argparse
import re
from pathlib import Path

from tool_agent.core import BoundedAgent, default_registry


def demo_actions(task: str) -> list[tuple[str, dict]]:
    actions = []
    match = re.search(r"(?:calculate|compute)\s+(.+?)(?:\s+and\s+|$)", task, re.IGNORECASE)
    if match:
        expression = match.group(1).casefold().strip()
        expression = re.sub(r"\b(multiplied by|times)\b", "*", expression)
        expression = re.sub(r"\b(divided by)\b", "/", expression)
        expression = re.sub(r"\b(plus)\b", "+", expression)
        expression = re.sub(r"\b(minus)\b", "-", expression)
        expression = re.sub(r"[^0-9+*/%(). -]", "", expression).strip().rstrip(".,!?;:")
        if expression:
            actions.append(("calculator", {"expression": expression}))
    search = re.sub(r"\b(find|search|look up)\b", "", task, flags=re.IGNORECASE).strip()
    if any(word in task.casefold() for word in ("find", "search", "procedure", "document", "note")):
        actions.append(("search_notes", {"query": search}))
    return actions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run a bounded local tool agent in deterministic demo mode.")
    parser.add_argument("task")
    parser.add_argument("--demo", action="store_true", help="Use a fixed, auditable task-to-tool planner")
    parser.add_argument("--notes", type=Path, default=Path(__file__).resolve().parents[1] / "sample_notes")
    parser.add_argument("--max-steps", type=int, default=4)
    args = parser.parse_args(argv)
    agent = BoundedAgent(default_registry(args.notes), args.max_steps)
    result = agent.run(demo_actions(args.task))
    print(result.answer)
    print(f"status={result.status} steps={result.steps} audit_sha256={result.audit_hash}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
