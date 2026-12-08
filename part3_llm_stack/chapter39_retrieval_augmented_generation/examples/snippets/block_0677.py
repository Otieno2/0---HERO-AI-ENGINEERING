message = build_rag_message("What is the deadline?", passages)
assert "[S1] Source: claims_policy.pdf, page 4" in message
assert "30 calendar days" in message
assert "QUESTION\nWhat is the deadline?" in message

empty_message = build_rag_message("What is the deadline?", [])
assert "[No passages were retrieved.]" in empty_message

try:
    build_rag_message("   ", passages)
except ValueError as error:
    print(error)
