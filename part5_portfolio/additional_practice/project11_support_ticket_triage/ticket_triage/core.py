from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable


PRIORITY_ORDER = {"low": 1, "medium": 2, "high": 3, "critical": 4}
CRITICAL_TERMS = ("production down", "production site is down", "site is down", "service is down", "outage", "security breach", "data loss", "account compromised")
HIGH_TERMS = ("cannot log in", "can't log in", "payment failed", "locked out")
MEDIUM_TERMS = ("slow", "intermittent", "timeout", "error message")


@dataclass(frozen=True)
class Ticket:
    ticket_id: str
    subject: str
    description: str


@dataclass(frozen=True)
class TriageResult:
    ticket_id: str
    priority: str
    queue: str
    suggested_response_hours: int
    reasons: tuple[str, ...]

    def to_dict(self) -> dict:
        return asdict(self)


def _contains_any(text: str, terms: Iterable[str]) -> list[str]:
    lowered = text.casefold()
    return [term for term in terms if term in lowered]


def triage(ticket: Ticket) -> TriageResult:
    text = f"{ticket.subject}\n{ticket.description}"
    critical = _contains_any(text, CRITICAL_TERMS)
    high = _contains_any(text, HIGH_TERMS)
    medium = _contains_any(text, MEDIUM_TERMS)

    if critical:
        priority, reasons = "critical", [f"critical signal: {term}" for term in critical]
    elif high:
        priority, reasons = "high", [f"high-priority signal: {term}" for term in high]
    elif medium:
        priority, reasons = "medium", [f"degradation signal: {term}" for term in medium]
    else:
        priority, reasons = "low", ["no configured urgency signal matched"]

    if _contains_any(text, ("security", "compromised", "breach")):
        queue = "security"
    elif _contains_any(text, ("production", "outage", "site is down", "service is down")):
        queue = "operations"
    elif _contains_any(text, ("payment", "invoice", "billing", "refund")):
        queue = "billing"
    elif _contains_any(text, ("login", "password", "locked out", "account")):
        queue = "access"
    else:
        queue = "general"

    hours = {"critical": 1, "high": 4, "medium": 24, "low": 72}[priority]
    return TriageResult(ticket.ticket_id, priority, queue, hours, tuple(reasons))
