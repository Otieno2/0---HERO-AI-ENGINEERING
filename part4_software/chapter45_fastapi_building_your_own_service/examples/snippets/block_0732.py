from fastapi import Depends, FastAPI, Request


app = FastAPI()


class CounterService:
    def total(self) -> int:
        return 42


def get_counter_service(request: Request) -> CounterService:
    return request.app.state.counter_service


@app.get("/count")
def read_count(
    service: CounterService = Depends(get_counter_service),
) -> dict[str, int]:
    return {"count": service.total()}
