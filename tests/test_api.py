from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


@patch("api.main.tutor.is_ollama_online")
def test_root_endpoint(mock_online):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "running"}


@patch("api.main.tutor.is_ollama_online")
def test_health_endpoint(mock_online):
    mock_online.return_value = True
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "running",
        "ollama_connected": True
    }


@patch("api.main.tutor.is_ollama_online")
@patch("api.main.tutor.sanitize_subject_path")
@patch("api.main.tutor.ask")
def test_ask_endpoint_success(mock_ask, mock_sanitize, mock_online):
    mock_online.return_value = True

    mock_path = MagicMock()
    mock_path.exists.return_value = True
    mock_sanitize.return_value = mock_path

    mock_ask.return_value = {
        "answer": "Gradient descent is an optimization algorithm.",
        "sources": [
            {
                "source": "ML_primary.pdf",
                "page": 42
            }
        ],
        "insufficient_context": False
    }

    response = client.post(
        "/ask",
        json={
            "question": "What is gradient descent?",
            "subject": "ML"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["answer"] == "Gradient descent is an optimization algorithm."
    assert len(data["sources"]) == 1
    assert data["sources"][0]["source"] == "ML_primary.pdf"
    assert data["sources"][0]["page"] == 42


@patch("api.main.tutor.is_ollama_online")
def test_ask_endpoint_ollama_offline(mock_online):
    mock_online.return_value = False

    response = client.post(
        "/ask",
        json={
            "question": "What is gradient descent?",
            "subject": "ML"
        }
    )

    assert response.status_code == 503
    assert "offline" in response.json()["detail"]


@patch("api.main.tutor.is_ollama_online")
@patch("api.main.tutor.sanitize_subject_path")
def test_ask_endpoint_invalid_subject(mock_sanitize, mock_online):
    mock_online.return_value = True
    mock_sanitize.side_effect = ValueError(
        "Access denied: Invalid subject path traversal detected."
    )

    response = client.post(
        "/ask",
        json={
            "question": "What is gradient descent?",
            "subject": "../traversal"
        }
    )

    assert response.status_code == 400
    assert "Access denied" in response.json()["detail"]


@patch("api.main.tutor.is_ollama_online")
@patch("api.main.tutor.sanitize_subject_path")
def test_ask_endpoint_missing_index(mock_sanitize, mock_online):
    mock_online.return_value = True

    mock_path = MagicMock()
    mock_path.exists.return_value = False
    mock_sanitize.return_value = mock_path

    response = client.post(
        "/ask",
        json={
            "question": "What is gradient descent?",
            "subject": "NonExistent"
        }
    )

    assert response.status_code == 404
    assert "No index found" in response.json()["detail"]
