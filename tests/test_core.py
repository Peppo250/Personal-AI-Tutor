from unittest.mock import MagicMock, patch

import pytest

from src.tutor.core import TutorRAG


def test_sanitize_subject_path():
    tutor = TutorRAG()

    # Valid subject path
    db_path = tutor.sanitize_subject_path("ML")
    assert db_path.name == "ML"
    assert "test_vector_db" in str(db_path.parent)

    # Path traversal attempt
    with pytest.raises(ValueError, match="Access denied"):
        tutor.sanitize_subject_path("../traversal_test")

    with pytest.raises(ValueError, match="Access denied"):
        tutor.sanitize_subject_path("ML/../../traversal_test")


@patch("urllib.request.urlopen")
def test_is_ollama_online_success(mock_urlopen):
    # Mock successful HTTP connection to Ollama
    mock_response = MagicMock()
    mock_response.status = 200
    mock_urlopen.return_value.__enter__.return_value = mock_response

    tutor = TutorRAG()
    assert tutor.is_ollama_online() is True


@patch("urllib.request.urlopen")
def test_is_ollama_online_failure(mock_urlopen):
    # Mock failed HTTP connection
    mock_urlopen.side_effect = Exception("Connection refused")

    tutor = TutorRAG()
    assert tutor.is_ollama_online() is False


def test_settings_loaded_from_env():
    from src.tutor.config import settings
    # conftest.py overrides settings variables
    assert settings.vector_db_dir == "test_vector_db"
    assert settings.llm_model == "mock-model"
    assert settings.embed_model == "mock-embed"


def test_extract_sources():
    tutor = TutorRAG()

    class MockDocument:
        def __init__(self, metadata):
            self.metadata = metadata

    docs = [
        MockDocument({"source_file": "book.pdf", "page": 0}),
        MockDocument({"source_file": "book.pdf", "page": 0}),  # Duplicate source-page
        MockDocument({"source_file": "book.pdf", "page": 9}),  # Numeric page
        MockDocument({"source_file": "notes.pdf", "page": "5"}),  # String representation page
        MockDocument({"source_file": "slides.pdf", "page": "intro"})  # Non-integer page fallback
    ]

    sources = tutor._extract_sources(docs)

    # Output should contain exactly 4 unique pages, deduplicated and 1-indexed
    assert len(sources) == 4
    assert sources[0] == {"source": "book.pdf", "page": 1}
    assert sources[1] == {"source": "book.pdf", "page": 10}
    assert sources[2] == {"source": "notes.pdf", "page": 6}
    assert sources[3] == {"source": "slides.pdf", "page": "intro"}

