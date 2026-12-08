from time import perf_counter
from uuid import uuid4


@application.middleware("http")
async def request_observability(request, call_next):
    request_id = str(uuid4())
    request.state.request_id = request_id
    started = perf_counter()

    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id

    duration_ms = round((perf_counter() - started) * 1_000, 2)
    logger.info(
        "request_completed",
        extra={
            "request_id": request_id,
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "duration_ms": duration_ms,
        },
    )
    return response
