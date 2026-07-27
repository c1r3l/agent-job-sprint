"""API tests for the question endpoint."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "app_name" in body
    assert "version" in body


def test_ask_question_success() -> None:
    payload = {
        "question": "What is the capital of France?",
        "metadata": {"source": "test"},
    }
    response = client.post("/questions", json=payload)
    assert response.status_code == 200

    body = response.json()
    assert body["status"] == "success"
    assert body["question"] == "What is the capital of France?"
    assert body["summary"].startswith("Received question:")
    assert body["request_id"]
    assert body["created_at"]
    assert body["metadata"] == {"source": "test"}
    assert len(body["answers"]) >= 2
    assert body["answers"][0]["key"] == "echo"


def test_ask_question_with_context() -> None:
    payload = {
        "question": "Summarize this",
        "context": {"doc_id": "abc", "lang": "en"},
    }
    response = client.post("/questions", json=payload)
    assert response.status_code == 200

    body = response.json()
    context_item = next(item for item in body["answers"] if item["key"] == "context_keys")
    assert set(context_item["value"]) == {"doc_id", "lang"}


def test_ask_question_empty_rejected() -> None:
    response = client.post("/questions", json={"question": ""})
    assert response.status_code == 422
