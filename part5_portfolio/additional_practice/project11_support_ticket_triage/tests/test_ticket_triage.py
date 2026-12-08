from ticket_triage.core import Ticket, triage


def test_critical_security_issue_is_routed_to_security():
    result = triage(Ticket("T1", "Possible breach", "A security breach exposed an account"))
    assert result.priority == "critical"
    assert result.queue == "security"
    assert result.suggested_response_hours == 1
    assert result.reasons


def test_payment_failure_is_high_billing():
    result = triage(Ticket("T2", "Payment failed", "Payment failed at checkout"))
    assert result.priority == "high"
    assert result.queue == "billing"


def test_unknown_request_is_low_general():
    result = triage(Ticket("T3", "Question", "How can I change the dashboard colour?"))
    assert result.priority == "low"
    assert result.queue == "general"


def test_production_site_down_phrase_is_critical():
    result = triage(Ticket("T4", "Production outage", "Our production site is down after deployment"))
    assert result.priority == "critical"
    assert result.queue == "operations"
    assert result.suggested_response_hours == 1
