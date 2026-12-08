try:
    result = service.ask(payload.question, payload.conversation_id)
except ValueError as exc:
    raise HTTPException(
        status_code=422,
        detail="The question could not be processed.",
    ) from exc
except BackendUnavailable as exc:
    logger.warning(
        "question_backend_unavailable",
        extra={"request_id": request_id},
    )
    raise HTTPException(
        status_code=503,
        detail="The AI backend is unavailable.",
    ) from exc
