"""AI_MODE switch: develop without spending Gemini credits, never on production."""

import io
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi import HTTPException

from config import Settings, get_settings


def _settings(**overrides: object) -> Settings:
    values: dict = {"allow_insecure_local": True, "gemini_api_key": "key", **overrides}
    return Settings(_env_file=None, **values)


class TestProductionGuard:
    def test_defaults_to_live(self, monkeypatch):
        monkeypatch.delenv("AI_MODE", raising=False)
        assert Settings(_env_file=None).ai_mode == "live"

    @pytest.mark.parametrize("mode", ["fake", "flash"])
    def test_non_live_mode_refused_outside_local_development(self, monkeypatch, mode):
        monkeypatch.setenv("AI_MODE", mode)
        monkeypatch.setenv("ALLOW_INSECURE_LOCAL", "false")
        for name in (
            "DATABASE_URL",
            "ADMIN_DATABASE_URL",
            "GEMINI_API_KEY",
            "ENCRYPTION_KEY",
            "SERVICE_TOKEN_PUBLIC_KEYS",
            "INTERNAL_CALLBACK_SECRET",
        ):
            monkeypatch.setenv(name, "set")
        with pytest.raises(RuntimeError, match="AI_MODE"):
            get_settings()

    def test_non_live_mode_allowed_for_local_development(self, monkeypatch):
        monkeypatch.setenv("AI_MODE", "fake")
        monkeypatch.setenv("ALLOW_INSECURE_LOCAL", "true")
        assert get_settings().ai_mode == "fake"

    def test_unknown_mode_is_rejected(self):
        with pytest.raises(ValueError):
            _settings(ai_mode="fak")


class TestFakeClient:
    @patch("gemini_client.genai.Client")
    async def test_never_touches_gemini_even_without_a_key(self, mock_client):
        from gemini_client import GeminiClient

        client = GeminiClient(_settings(ai_mode="fake", gemini_api_key=""))
        text = await client.generate("prompt")
        vector = await client.embed("some text")

        mock_client.assert_not_called()
        assert "[FAKE AI" in text
        assert len(vector) == 3072
        assert any(vector), "a zero vector makes cosine distance undefined"

    async def test_embeddings_are_repeatable_and_text_dependent(self):
        from gemini_client import GeminiClient

        client = GeminiClient(_settings(ai_mode="fake"))
        assert await client.embed("a") == await client.embed("a")
        assert await client.embed("a") != await client.embed("b")


class TestFlashAndLive:
    @pytest.mark.parametrize(
        ("mode", "expected_model"),
        [("flash", "models/gemini-2.5-flash"), ("live", "models/gemini-2.5-pro")],
    )
    @patch("gemini_client.genai.Client")
    async def test_generation_model(self, mock_client, mode, expected_model):
        from gemini_client import GeminiClient

        generate = mock_client.return_value.models.generate_content
        generate.return_value.text = "ok"
        await GeminiClient(_settings(ai_mode=mode)).generate(
            "prompt", model="models/gemini-2.5-pro"
        )
        assert generate.call_args.kwargs["model"] == expected_model


class TestBranching:
    @patch("branching.genai.Client")
    async def test_fake_mode_routes_deterministically(self, mock_client):
        from branching import determine_next_node_with_ai

        node = {
            "id": "q1",
            "question_type": "text_input",
            "edges": [
                {"target": "a", "condition": "Villa"},
                {"target": "b", "condition": "Flat"},
                {"target": "c", "condition": "any"},
            ],
        }
        result = await determine_next_node_with_ai(
            node, "Flat", {}, [], [], _settings(ai_mode="fake")
        )

        mock_client.assert_not_called()
        assert (result.target_id, result.ai_used) == ("b", False)


class TestKnowledgeBaseProtection:
    async def test_cpp_ingest_refused_in_fake_mode(self):
        """Fake vectors in cpp_chunks would silently corrupt the knowledge base."""
        from routers import cpp_admin

        upload = MagicMock()
        upload.read = AsyncMock(return_value=io.BytesIO(b"# Title\n\ntext").getvalue())
        conn = AsyncMock()
        fake = _settings(ai_mode="fake")
        with patch.object(cpp_admin, "get_settings", return_value=fake):  # noqa: SIM117
            with pytest.raises(HTTPException) as exc:
                await cpp_admin.ingest_cpp_document(MagicMock(), upload, "CPP-01", conn)

        assert exc.value.status_code == 409
        conn.execute.assert_not_called()


class TestHealthReportsMode:
    """The audit script asks the *running* server which mode it is in."""

    @pytest.mark.parametrize(("mode", "extra"), [("live", {}), ("fake", {"ai_mode": "fake"})])
    def test_mode_is_exposed_only_when_not_live(self, monkeypatch, mode, extra):
        from fastapi.testclient import TestClient

        from main import app

        pool = MagicMock()
        pool.acquire.return_value.__aenter__ = AsyncMock(return_value=AsyncMock())
        pool.acquire.return_value.__aexit__ = AsyncMock(return_value=None)
        monkeypatch.setattr(app.state, "pool", pool, raising=False)
        monkeypatch.setattr(app.state, "ai_mode", mode, raising=False)

        body = TestClient(app).get("/health").json()
        assert body == {"status": "healthy", "service": "raivan-ai", **extra}
