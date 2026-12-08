def ask_question(question: str, thread_id: str = "default") -> None:
    retrieved = retrieve(question)
    selected = pack_passages(retrieved, MAX_EVIDENCE_CHARS)
    history = load_history(thread_id)
    user_message = build_user_message(question, selected)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_message})

    answer = chat(messages)
    print("\nANSWER\n------")
    print(answer)

    warnings = citation_warnings(answer, selected)
    if warnings:
        print("\nCITATION WARNINGS\n-----------------")
        for warning in warnings:
            print(f"- {warning}")

    print("\nRETRIEVED SOURCES\n-----------------")
    if not selected:
        print("No evidence was retrieved. Treat the answer as an abstention check.")
    else:
        for label, passage in selected:
            location = f", page {passage.page}" if passage.page is not None else ""
            print(
                f"[{label}] {passage.source}{location}; "
                f"cosine similarity={passage.similarity:.3f}; "
                f"chunk={passage.chunk_index}"
            )

    save_history(thread_id, "user", question)
    save_history(thread_id, "assistant", answer)
