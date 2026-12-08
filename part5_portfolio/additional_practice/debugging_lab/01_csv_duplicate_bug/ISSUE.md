# Debugging issue 01 — duplicate email addresses are missed

**Observed behaviour:** the audit helper treats two records as distinct even though the organisation's email policy says addresses are compared without case sensitivity.

**Reproduce:** run `python -m pytest -q` in this directory.

**Expected behaviour:** the test identifies the duplicate pair and reports the later row.

**Investigation prompts:**

1. What exact string is stored in the `seen` collection?
2. Should leading/trailing spaces matter?
3. Should letter case matter for this field under the stated policy?
4. Add a regression test for whitespace as well as case.

Do not change the acceptance test's expected policy to match the buggy implementation.
