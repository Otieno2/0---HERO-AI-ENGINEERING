passages = [
    RetrievedPassage(
        label="S1",
        source="claims_policy.pdf",
        page=4,
        text="A standard claim must be filed within 30 calendar days.",
    ),
    RetrievedPassage(
        label="S2",
        source="claims_policy.pdf",
        page=5,
        text="A late claim is referred to the review team.",
    ),
]

message = build_rag_message(
    "How long does a standard claim have to be filed within?",
    passages,
)
print(message)
