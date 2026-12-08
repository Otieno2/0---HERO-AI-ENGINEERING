for index, piece in enumerate(windows):
    content_hash = hashlib.sha256(piece.encode("utf-8")).hexdigest()
    identity = f"{source_key}|{page_number}|{index}|{content_hash}"
    chunk_id = hashlib.sha256(identity.encode("utf-8")).hexdigest()
