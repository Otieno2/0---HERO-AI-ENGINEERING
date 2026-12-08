answerable = run_question("What is the deadline?", demo_retrieve, demo_generate)
assert answerable.status == "completed"
assert answerable.trace == ["received", "retrieving", "generating", "finished"]

unanswerable = run_question("What is the bank account?", demo_retrieve, demo_generate)
assert unanswerable.status == "abstained"
assert "generating" not in unanswerable.trace

empty = run_question("   ", demo_retrieve, demo_generate)
assert empty.status == "invalid_input"
assert empty.trace == ["received"]
