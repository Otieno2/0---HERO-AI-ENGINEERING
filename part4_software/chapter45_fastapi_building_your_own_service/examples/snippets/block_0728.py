from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


app = FastAPI()


class EchoRequest(BaseModel):
    message: str = Field(min_length=1, max_length=200)


@app.post("/echo")
def echo(payload: EchoRequest) -> dict[str, str]:
    message = payload.message.strip()
    if not message:
        raise HTTPException(
            status_code=422,
            detail="message must contain a non-whitespace character",
        )
    return {"received": message}
