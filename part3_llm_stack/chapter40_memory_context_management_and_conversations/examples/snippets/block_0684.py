from datetime import date


def memory_is_usable(
    record: dict,
    requested_scope: str,
    today: date,
) -> bool:
    """Check status, scope and expiry before considering relevance."""
    if record.get("status") != "active":
        return False

    if record.get("scope") != requested_scope:
        return False

    expires_at = record.get("expires_at")
    if expires_at is not None:
        expiry_date = date.fromisoformat(expires_at)
        if expiry_date < today:
            return False

    return True


memories = [
    {
        "key": "answer_style",
        "value": "Use short explanations",
        "source": "user-approved setting",
        "scope": "project:rag-workbench",
        "status": "active",
        "expires_at": None,
    },
    {
        "key": "deadline",
        "value": "Submit by Friday",
        "source": "meeting note from last month",
        "scope": "project:old-demo",
        "status": "active",
        "expires_at": "2026-11-01",
    },
]

for memory in memories:
    if memory_is_usable(memory, "project:rag-workbench", date(2026, 12, 1)):
        print(memory["key"], "=", memory["value"])
