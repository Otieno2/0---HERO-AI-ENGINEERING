from pydantic import BaseModel


class SourceRecord(BaseModel):
    filename: str
    page: int | None = None


class QuestionResponse(BaseModel):
    answer: str
    sources: list[SourceRecord]
