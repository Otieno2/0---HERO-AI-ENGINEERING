from fastapi import FastAPI


app = FastAPI(title="Hero Learning API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
