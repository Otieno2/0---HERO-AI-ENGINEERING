from pii_auditor.core import redact_text, scan_text


def test_detects_email_phone_and_token_without_returning_values():
    text = "Contact a@example.test or +1 (555) 123-4567; token sk-THISISNOTREAL123456"
    findings = scan_text(text)
    assert {item.kind for item in findings} == {"email", "phone", "api_token"}
    assert all(item.start < item.end for item in findings)


def test_redaction_replaces_all_detected_spans():
    text = "Email a@example.test"
    redacted, findings = redact_text(text)
    assert len(findings) == 1
    assert "a@example.test" not in redacted
    assert "[REDACTED]" in redacted


def test_ordinary_text_is_unchanged():
    original = "No contact details here."
    redacted, findings = redact_text(original)
    assert redacted == original
    assert findings == []
