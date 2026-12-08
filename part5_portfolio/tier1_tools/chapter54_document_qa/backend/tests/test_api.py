from fastapi.testclient import TestClient

from document_qa.api import create_app


def test_upload_and_question(tmp_path):
    client = TestClient(create_app(tmp_path))
    response = client.post("/v1/documents", files={"file": ("rule.md", b"Report incidents immediately.", "text/markdown")})
    assert response.status_code == 200
    response = client.post("/v1/question", json={"question": "How do I report incidents?"})
    assert response.status_code == 200
    assert response.json()["status"] == "RETRIEVED"


def test_authentication_is_enforced_when_configured(tmp_path):
    client = TestClient(create_app(tmp_path, api_token="secret-test-token"))
    assert client.get("/v1/documents").status_code == 401
    assert client.get("/v1/documents", headers={"X-API-Key": "secret-test-token"}).status_code == 200


def test_rejects_executable_upload(tmp_path):
    client = TestClient(create_app(tmp_path))
    response = client.post("/v1/documents", files={"file": ("bad.exe", b"x", "application/octet-stream")})
    assert response.status_code == 415
