from buggy_priority import most_urgent_priority


def test_critical_outweighs_high_when_both_signals_match():
    assert most_urgent_priority(["high", "critical"]) == "critical"


def test_high_outweighs_medium():
    assert most_urgent_priority(["medium", "high"]) == "high"
