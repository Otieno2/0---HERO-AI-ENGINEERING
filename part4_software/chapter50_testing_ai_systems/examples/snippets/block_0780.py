import json

from app.rag_service import RAGService
from app.settings import Settings


def test_history_is_limited_to_the_selected_conversation(tmp_path):
    history_path = tmp_path / "history.jsonl"
    records = [
        {"conversation_id": "alpha", "role": "user", "content": "first question"},
        {"conversation_id": "beta", "role": "user", "content": "private other chat"},
        {"conversation_id": "alpha", "role": "assistant", "content": "first answer"},
        {"conversation_id": "alpha", "role": "user", "content": "second question"},
    ]
    history_path.write_text(
        "".join(json.dumps(record) + "\n" for record in records),
        encoding="utf-8",
    )

    settings = Settings(
        _env_file=None,
        app_environment="test",
        history_path=history_path,
        max_history_messages=3,
        max_history_chars=200,
    )
    service = RAGService(settings)

    selected = service._load_history("alpha")

    assert [item["role"] for item in selected] == ["user", "assistant", "user"]
    assert "private other chat" not in " ".join(item["content"] for item in selected)
