matching = next(
    (
        candidate
        for candidate in candidates
        if normalise(quote) in normalise(candidate.text)
    ),
    None,
)

if matching is None:
    rejected.append({
        "index": index,
        "reason": "source, page or exact quotation could not be verified",
    })
else:
    verified.append({
        "claim": text.strip(),
        "source_id": source_id,
        "page": matching.page,
        "section": matching.section,
        "quote": quote.strip(),
    })
