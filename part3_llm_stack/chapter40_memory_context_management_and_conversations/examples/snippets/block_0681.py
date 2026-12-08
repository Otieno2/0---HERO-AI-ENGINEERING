def select_recent(
    messages: list[dict[str, str]],
    max_messages: int,
    max_chars: int,
) -> list[dict[str, str]]:
    """Return whole, recent messages under simple count and character limits."""
    if max_messages < 0 or max_chars < 0:
        raise ValueError("history limits cannot be negative")

    selected_newest_first = []
    used_chars = 0

    for message in reversed(messages):
        role = message.get("role")
        content = message.get("content")

        if role not in {"user", "assistant"} or not isinstance(content, str):
            raise ValueError("each message needs a valid role and text content")

        message_cost = len(role) + len(content)
        if len(selected_newest_first) >= max_messages:
            break
        if used_chars + message_cost > max_chars:
            break

        selected_newest_first.append(
            {"role": role, "content": content}
        )
        used_chars += message_cost

    return list(reversed(selected_newest_first))
