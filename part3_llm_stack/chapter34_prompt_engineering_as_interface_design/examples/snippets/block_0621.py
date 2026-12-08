# promptkit/suite.py
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field


def template_hash(template: str) -> str:
    '''Version by content. Numbers lie; hashes do not.'''
    return hashlib.sha256(template.encode()).hexdigest()[:12]


@dataclass
class Trial:
    case_id: str
    passed: bool
    failures: list[str]
    output: str


def run_suite(suite, template, model, trials: int = 5) -> dict:
    results: dict[str, list[Trial]] = {c.id: [] for c in suite}
    for _ in range(trials):
        for case in suite:
            prompt = render(template, **case.inputs)
            text = model(prompt, case.id)
            verdicts = [(fn.__name__, *fn(text, case)) for fn in case.checks]
            results[case.id].append(Trial(
                case_id=case.id,
                passed=all(ok for _, ok, _ in verdicts),
                failures=[name for name, ok, _ in verdicts if not ok],
                output=text,
            ))
    n_cases = len(suite)
    total = sum(len(v) for v in results.values())
    passes = sum(t.passed for v in results.values() for t in v)
    return {"template_hash": template_hash(template), "trials": trials,
            "cases": n_cases, "passes": passes, "total": total,
            "rate": passes / total if total else 0.0, "detail": results}
