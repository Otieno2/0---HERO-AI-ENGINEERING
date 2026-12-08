from resume_analyzer.core import analyse_resume, redact_personal_data, validate_analysis


def test_redacts_contact_details_and_sensitive_lines():
    safe, labels = redact_personal_data("Email: a@example.com\nAge: 30\nCall +1 555 111 2222")
    assert "a@example.com" not in safe
    assert "555 111 2222" not in safe
    assert labels == ["Age"]


def test_evidence_is_exact_quote_not_score():
    criteria = [{"id": "python", "label": "Python", "description": "Python software"}]
    result, warnings = analyse_resume("Wrote Python software.", criteria)
    assert result["criteria"][0]["evidence_quotes"] == ["Wrote Python software."]
    assert "score" not in result
    assert not warnings


def test_fabricated_quote_is_flagged():
    criteria = [{"id": "python", "label": "Python", "description": "Python"}]
    data = {"evidence_summary": "x", "criteria": [{"criterion_id": "python", "evidence_quotes": ["Python expert"], "status": "found"}], "questions_for_human": [], "limitations": []}
    _, warnings = validate_analysis(data, "Used Python weekly.", criteria)
    assert any("not found verbatim" in x for x in warnings)
