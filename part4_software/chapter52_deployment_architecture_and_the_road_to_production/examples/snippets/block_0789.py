from fastapi import HTTPException, status


def check_readiness(service) -> dict:
    if not service.is_ready():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="The application is not ready to answer questions.",
        )

    return {"status": "ok", "detail": "Required dependencies are ready."}
