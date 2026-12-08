from __future__ import annotations

import os
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, File, Header, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from document_qa.service import DocumentService, MAX_UPLOAD_BYTES


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


def create_app(data_dir: Path | None = None, api_token: str | None = None) -> FastAPI:
    root = Path(data_dir or os.getenv("HERO_DATA_DIR", "./data"))
    service = DocumentService(root)
    expected_token = api_token if api_token is not None else os.getenv("HERO_API_TOKEN", "")
    app = FastAPI(title="0 to HERO — Document Q&A", version="0.1.0")
    app.state.document_service = service

    async def require_key(x_api_key: Annotated[str | None, Header()] = None):
        if expected_token and x_api_key != expected_token:
            raise HTTPException(status_code=401, detail="Missing or invalid API token")

    @app.get("/health/live")
    def live():
        return {"status": "ok"}

    @app.get("/")
    def index():
        page = Path(__file__).resolve().parents[1] / "static" / "index.html"
        return FileResponse(page)

    @app.get("/v1/documents", dependencies=[Depends(require_key)])
    def list_documents():
        return {"documents": service.list_documents()}

    @app.post("/v1/documents", dependencies=[Depends(require_key)])
    async def upload_document(file: UploadFile = File(...)):
        if not file.filename:
            raise HTTPException(status_code=400, detail="A filename is required")
        suffix = Path(file.filename).suffix.casefold()
        if suffix not in {".txt", ".md"}:
            raise HTTPException(status_code=415, detail="Only .txt and .md files are supported")
        content = await file.read(MAX_UPLOAD_BYTES + 1)
        if len(content) > MAX_UPLOAD_BYTES:
            raise HTTPException(status_code=413, detail="File is too large")
        try:
            chunks = service.add_document(file.filename, content)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        return {"filename": Path(file.filename).name, "chunks": chunks}

    @app.post("/v1/question", dependencies=[Depends(require_key)])
    def ask(request: QuestionRequest):
        try:
            return service.ask(request.question)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

    return app


app = create_app()
