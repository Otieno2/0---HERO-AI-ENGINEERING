def validate_analysis(data, resume_text, criteria):
    required = {
        "evidence_summary",
        "criteria",
        "questions_for_human",
        "limitations",
    }
    missing = required - data.keys()
    if missing:
        raise ValueError(f"Analysis is missing fields: {', '.join(sorted(missing))}")

    allowed_ids = {item["id"] for item in criteria}
    returned_ids = set()
    warnings = []
    source = " ".join(resume_text.casefold().split())

    for item in data["criteria"]:
        criterion_id = item.get("criterion_id")
        if criterion_id not in allowed_ids:
            warnings.append(f"Unknown criterion id: {criterion_id}")
            continue
        returned_ids.add(criterion_id)
        for quote in item.get("evidence_quotes", []):
            normalised_quote = " ".join(quote.casefold().split())
            if normalised_quote not in source:
                warnings.append(
                    f"Quote for {criterion_id} was not found verbatim in the resume"
                )

    for missing_id in sorted(allowed_ids - returned_ids):
        warnings.append(f"No result returned for criterion: {missing_id}")

    return data, warnings
