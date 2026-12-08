from email_assistant.core import build_prompts, create_draft, parse_email

SAMPLE = b"From: Pat Example <pat@example.invalid>\nTo: Alex <alex@example.invalid>\nSubject: Test\nContent-Type: text/plain; charset=utf-8\n\nCan you confirm Friday?\n"


def test_parse_email_headers_and_body():
    item = parse_email(SAMPLE)
    assert item.sender.startswith("Pat Example")
    assert item.subject == "Test"
    assert "confirm Friday" in item.body


def test_build_prompts_mark_message_as_untrusted():
    item = parse_email(SAMPLE)
    system, user = build_prompts(item, "Ask for confirmation")
    assert "untrusted" in system
    assert "ORIGINAL EMAIL" in user


def test_demo_generates_draft_not_send_action():
    item = parse_email(SAMPLE)
    output = create_draft(item, "Ask for confirmation")
    assert "Draft only" in output
    assert "send" in output.casefold()


def test_rejects_empty_goal():
    item = parse_email(SAMPLE)
    try:
        build_prompts(item, "  ")
    except ValueError as exc:
        assert "goal" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
