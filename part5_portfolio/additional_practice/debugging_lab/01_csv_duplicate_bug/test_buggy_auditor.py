from buggy_auditor import duplicate_email_rows


def test_email_duplicate_policy_ignores_case_and_outer_spaces():
    emails = [" Alice@Example.test ", "bob@example.test", "alice@example.test"]
    assert duplicate_email_rows(emails) == [(1, 3)]
