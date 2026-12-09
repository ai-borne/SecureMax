"""Tests for gemini_client — thin async wrapper around genai.Client."""

import logging
from unittest.mock import MagicMock, patch

import pytest

from gemini_client import GeminiClient, GeminiError


@pytest.fixture()
def mock_settings():
    settings = MagicMock()
    settings.gemini_api_key = "test-key-123"
    return settings


class TestGeminiClientInit:
    def test_requires_api_key(self) -> None:
        settings = MagicMock()
        settings.gemini_api_key = ""
        with pytest.raises(ValueError, match="GEMINI_API_KEY"):
            GeminiClient(settings)

    def test_accepts_valid_key(self, mock_settings) -> None:
        client = GeminiClient(mock_settings)
        assert client is not None


class TestGeminiGenerate:
    @patch("gemini_client.genai.Client")
    def test_returns_text_response(self, mock_cls, mock_settings) -> None:
        mock_genai = MagicMock()
        response = MagicMock()
        response.text = "Generated summary text"
        mock_genai.models.generate_content.return_value = response
        mock_cls.return_value = mock_genai

        client = GeminiClient(mock_settings)
        result = client._generate_sync("test prompt", "models/gemini-2.5-pro")
        assert result == "Generated summary text"

    @patch("gemini_client.genai.Client")
    def test_retries_on_server_error(self, mock_cls, mock_settings) -> None:
        mock_genai = MagicMock()
        response = MagicMock()
        response.text = "OK after retry"
        mock_genai.models.generate_content.side_effect = [
            Exception("503 Service Unavailable"),
            response,
        ]
        mock_cls.return_value = mock_genai

        client = GeminiClient(mock_settings, max_retries=2, retry_delay=0.0)
        result = client._generate_sync("prompt", "models/gemini-2.5-pro")
        assert result == "OK after retry"
        assert mock_genai.models.generate_content.call_count == 2

    @patch("gemini_client.genai.Client")
    def test_raises_after_max_retries(self, mock_cls, mock_settings) -> None:
        mock_genai = MagicMock()
        mock_genai.models.generate_content.side_effect = Exception("500 error")
        mock_cls.return_value = mock_genai

        client = GeminiClient(mock_settings, max_retries=2, retry_delay=0.0)
        with pytest.raises(GeminiError, match="after 2 retries"):
            client._generate_sync("prompt", "models/gemini-2.5-pro")


class TestGeminiEmbed:
    @patch("gemini_client.genai.Client")
    def test_returns_float_list(self, mock_cls, mock_settings) -> None:
        mock_genai = MagicMock()
        embedding_obj = MagicMock()
        embedding_obj.values = [0.1, 0.2, 0.3]
        result_obj = MagicMock()
        result_obj.embeddings = [embedding_obj]
        mock_genai.models.embed_content.return_value = result_obj
        mock_cls.return_value = mock_genai

        client = GeminiClient(mock_settings)
        embedding = client._embed_sync("test query", "models/gemini-embedding-2")
        assert embedding == [0.1, 0.2, 0.3]
        assert all(isinstance(v, float) for v in embedding)

    @patch("gemini_client.genai.Client")
    def test_embed_retries_on_failure(self, mock_cls, mock_settings) -> None:
        mock_genai = MagicMock()
        embedding_obj = MagicMock()
        embedding_obj.values = [0.5] * 10
        result_obj = MagicMock()
        result_obj.embeddings = [embedding_obj]
        mock_genai.models.embed_content.side_effect = [
            RuntimeError("transient"),
            result_obj,
        ]
        mock_cls.return_value = mock_genai

        client = GeminiClient(mock_settings, max_retries=2, retry_delay=0.0)
        embedding = client._embed_sync("query", "models/gemini-embedding-2")
        assert len(embedding) == 10

    @patch("gemini_client.genai.Client")
    def test_embed_raises_after_max_retries(self, mock_cls, mock_settings) -> None:
        mock_genai = MagicMock()
        mock_genai.models.embed_content.side_effect = RuntimeError("down")
        mock_cls.return_value = mock_genai

        client = GeminiClient(mock_settings, max_retries=2, retry_delay=0.0)
        with pytest.raises(GeminiError, match="after 2 retries"):
            client._embed_sync("query", "models/gemini-embedding-2")


def _api_error(code: int, status: str):
    from google.genai import errors

    cls = errors.ServerError if code >= 500 else errors.ClientError
    return cls(code, {"error": {"code": code, "message": "secret prompt echo", "status": status}})


def _client(mock_cls, mock_settings, **kw):
    mock_genai = MagicMock()
    mock_cls.return_value = mock_genai
    return GeminiClient(mock_settings, max_retries=3, retry_delay=5.0, **kw), mock_genai


class TestPermanentErrorsAreNotRetried:
    """N7: billing/auth/bad-request errors cannot succeed on retry, so fail at once."""

    @pytest.mark.parametrize(
        ("code", "status"),
        [
            (400, "INVALID_ARGUMENT"),
            (401, "UNAUTHENTICATED"),
            (402, "PAYMENT_REQUIRED"),
            (403, "PERMISSION_DENIED"),
            (404, "NOT_FOUND"),
        ],
    )
    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_generate_fails_on_first_attempt(
        self, mock_cls, mock_sleep, code, status, mock_settings
    ) -> None:
        client, genai = _client(mock_cls, mock_settings)
        genai.models.generate_content.side_effect = _api_error(code, status)
        with pytest.raises(GeminiError):
            client._generate_sync("prompt", "models/gemini-2.5-pro")
        assert genai.models.generate_content.call_count == 1
        mock_sleep.assert_not_called()

    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_embed_fails_on_first_attempt(self, mock_cls, mock_sleep, mock_settings) -> None:
        client, genai = _client(mock_cls, mock_settings)
        genai.models.embed_content.side_effect = _api_error(402, "PAYMENT_REQUIRED")
        with pytest.raises(GeminiError):
            client._embed_sync("query", "models/gemini-embedding-2")
        assert genai.models.embed_content.call_count == 1
        mock_sleep.assert_not_called()


class TestTransientErrorsStillRetry:
    @pytest.mark.parametrize(
        ("code", "status"), [(429, "RESOURCE_EXHAUSTED"), (503, "UNAVAILABLE")]
    )
    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_retries_then_recovers(self, mock_cls, mock_sleep, code, status, mock_settings) -> None:
        client, genai = _client(mock_cls, mock_settings)
        ok = MagicMock()
        ok.text = "fine"
        genai.models.generate_content.side_effect = [_api_error(code, status), ok]
        assert client._generate_sync("prompt", "models/gemini-2.5-pro") == "fine"
        assert genai.models.generate_content.call_count == 2
        mock_sleep.assert_called_once()

    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_429_exhausts_all_attempts(self, mock_cls, mock_sleep, mock_settings) -> None:
        client, genai = _client(mock_cls, mock_settings)
        genai.models.generate_content.side_effect = _api_error(429, "RESOURCE_EXHAUSTED")
        with pytest.raises(GeminiError, match="after 3 retries"):
            client._generate_sync("prompt", "models/gemini-2.5-pro")
        assert genai.models.generate_content.call_count == 3


class TestFailureAlert:
    """N7: a call that finally fails logs one ERROR (Sentry turns ERROR logs into events)."""

    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_credits_exhausted_logs_one_error_with_code_and_status(
        self, mock_cls, mock_sleep, mock_settings, caplog
    ) -> None:
        client, genai = _client(mock_cls, mock_settings)
        genai.models.generate_content.side_effect = _api_error(402, "PAYMENT_REQUIRED")
        with caplog.at_level(logging.WARNING, logger="gemini_client"), pytest.raises(GeminiError):
            client._generate_sync("my private prompt", "models/gemini-2.5-pro")
        errors = [r for r in caplog.records if r.levelno >= logging.ERROR]
        assert len(errors) == 1
        assert "402" in errors[0].getMessage()
        assert "PAYMENT_REQUIRED" in errors[0].getMessage()

    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_spending_cap_after_retries_logs_error(
        self, mock_cls, mock_sleep, mock_settings, caplog
    ) -> None:
        client, genai = _client(mock_cls, mock_settings)
        genai.models.embed_content.side_effect = _api_error(429, "RESOURCE_EXHAUSTED")
        with caplog.at_level(logging.WARNING, logger="gemini_client"), pytest.raises(GeminiError):
            client._embed_sync("query", "models/gemini-embedding-2")
        errors = [r for r in caplog.records if r.levelno >= logging.ERROR]
        assert len(errors) == 1
        assert "429" in errors[0].getMessage()

    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_error_log_has_no_prompt_or_provider_message(
        self, mock_cls, mock_sleep, mock_settings, caplog
    ) -> None:
        client, genai = _client(mock_cls, mock_settings)
        genai.models.generate_content.side_effect = _api_error(402, "PAYMENT_REQUIRED")
        with caplog.at_level(logging.WARNING, logger="gemini_client"), pytest.raises(GeminiError):
            client._generate_sync("my private prompt", "models/gemini-2.5-pro")
        error_text = " ".join(r.getMessage() for r in caplog.records if r.levelno >= logging.ERROR)
        assert "my private prompt" not in error_text
        assert "secret prompt echo" not in error_text

    @patch("gemini_client.time.sleep")
    @patch("gemini_client.genai.Client")
    def test_recovered_retry_does_not_log_error(
        self, mock_cls, mock_sleep, mock_settings, caplog
    ) -> None:
        client, genai = _client(mock_cls, mock_settings)
        ok = MagicMock()
        ok.text = "fine"
        genai.models.generate_content.side_effect = [_api_error(503, "UNAVAILABLE"), ok]
        with caplog.at_level(logging.WARNING, logger="gemini_client"):
            client._generate_sync("prompt", "models/gemini-2.5-pro")
        assert not [r for r in caplog.records if r.levelno >= logging.ERROR]
