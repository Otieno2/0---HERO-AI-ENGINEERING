import logging

logger = logging.getLogger(__name__)


def record_ingestion(document_id: str, chunks_indexed: int) -> None:
    logger.info(
        "document_ingested",
        extra={
            "document_id": document_id,
            "chunks_indexed": chunks_indexed,
        },
    )
