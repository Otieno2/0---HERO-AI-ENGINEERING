from typing import Literal

from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2_000)
    conversation_id: str = Field(
        default="default",
        min_length=1,
        max_length=64,
        pattern=r"^[A-Za-z0-9_-]+$",
    )


class SourceRecord(BaseModel):
    label: str
    source: str
    page: int | None = None
    chunk_index: int = Field(ge=0)
    similarity: float = Field(ge=-1.0, le=1.0)


class QuestionResponse(BaseModel):
    request_id: str
    status: Literal["generated", "needs_review", "abstained"]
    answer: str
    sources: list[SourceRecord]
    citation_warnings: list[str]
    chat_model: str
