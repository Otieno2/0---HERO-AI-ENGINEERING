import uvicorn

if __name__ == "__main__":
    uvicorn.run("document_qa.api:app", host="127.0.0.1", port=8000, reload=False)
