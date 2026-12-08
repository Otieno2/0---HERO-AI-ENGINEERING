@application.post(
    "/v1/questions",
    response_model=QuestionResponse,
    tags=["questions"],
)
def ask_question(
    payload: QuestionRequest,
    service=Depends(get_rag_service),
) -> QuestionResponse:
    request_id = str(uuid4())
    try:
        result = service.ask(payload.question, payload.conversation_id)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except BackendUnavailable as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Unexpected question-processing failure: %s", request_id)
        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed. Reference: {request_id}",
        ) from exc

    return QuestionResponse(request_id=request_id, **result)
