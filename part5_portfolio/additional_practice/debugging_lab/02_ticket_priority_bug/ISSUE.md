# Debugging issue 02 — severity selection is inconsistent

**Observed behaviour:** when a ticket matches multiple severity signals, the selected priority is not always the most urgent one.

**Reproduce:** run `python -m pytest -q` in this directory.

**Expected behaviour:** `critical` outranks `high`, which outranks `medium`, which outranks `low`.

**Investigation prompts:**

1. Are priority labels numbers or strings?
2. What does Python compare when strings are ordered?
3. Where should the explicit business ordering live?
4. Add a test for every pair of adjacent priorities.
