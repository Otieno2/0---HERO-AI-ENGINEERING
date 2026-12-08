# Debugging issue 03 — reciprocal rank has an off-by-one defect

**Observed behaviour:** a relevant document ranked first causes an exception; a relevant document lower in the list receives an incorrect reciprocal-rank value.

**Reproduce:** run `python -m pytest -q` in this directory.

**Expected behaviour:** ranks are counted from 1. A relevant result at rank 1 has reciprocal rank 1.0, rank 2 has 0.5, rank 3 has approximately 0.3333, and no relevant result has 0.0.

**Investigation prompts:**

1. What index does `enumerate` return by default?
2. Does information-retrieval rank numbering start at zero or one?
3. What should happen when the relevant item is first?
4. What should happen when no relevant item exists?
