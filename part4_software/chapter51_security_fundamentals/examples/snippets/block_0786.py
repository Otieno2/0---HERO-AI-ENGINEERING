from fastapi import HTTPException, UploadFile


async def read_bounded_upload(file: UploadFile, maximum_bytes: int) -> bytes:
    content = await file.read(maximum_bytes + 1)
    await file.close()

    if len(content) > maximum_bytes:
        raise HTTPException(status_code=413, detail="Uploaded file is too large.")

    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    return content
