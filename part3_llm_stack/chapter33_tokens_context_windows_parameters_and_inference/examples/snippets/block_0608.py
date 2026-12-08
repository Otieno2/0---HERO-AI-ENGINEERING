# tokkit/plan.py
from __future__ import annotations

from dataclasses import dataclass, field

PROTECTED = ("system", "question")
DROP_ORDER = ("history", "documents")          # history first: cheapest to lose


class CannotFit(Exception):
    '''The protected parts alone exceed the budget.'''


@dataclass
class Plan:
    parts: dict[str, str]
    tokens: dict[str, int]
    window: int
    reserve: int
    dropped: list[tuple[str, int]] = field(default_factory=list)

    @property
    def used(self) -> int:
        return sum(self.tokens.values())

    @property
    def fits(self) -> bool:
        return self.used + self.reserve <= self.window

    def report(self) -> str:
        rows = [f"{name:<12}{n:>7} tokens" for name, n in self.tokens.items()]
        rows.append(f"{'reserved':<12}{self.reserve:>7} tokens")
        rows.append(f"{'total':<12}{self.used + self.reserve:>7} of {self.window}")
        if self.dropped:
            rows.append("dropped: " + ", ".join(f"{n} ({t} tokens)" for n, t in self.dropped))
        return "\n".join(rows)


def plan(parts: dict[str, str], window: int, reserve: int, count) -> Plan:
    tokens = {name: count(text) for name, text in parts.items()}
    if sum(tokens.get(p, 0) for p in PROTECTED) + reserve > window:
        raise CannotFit("protected parts plus reserve exceed the window")
    result = Plan(dict(parts), tokens, window, reserve)
    for name in DROP_ORDER:
        if result.fits:
            break
        if name in result.parts:
            result.dropped.append((name, result.tokens.pop(name)))
            result.parts.pop(name)
    if not result.fits:
        raise CannotFit("even after dropping trim-ables, the request does not fit")
    return result
