"""
SSOT configuration for FastAPI AI service.
All environment variables and constants centralised here.
"""

from typing import Literal

from pydantic_settings import BaseSettings

_REQUIRED_IN_PROD = (
    "database_url",
    "admin_database_url",
    "gemini_api_key",
    "encryption_key",
    "service_token_public_keys",
    "internal_callback_secret",
)


class Settings(BaseSettings):
    # Database URLs: separate roles for security isolation
    database_url: str = ""  # app_user role — main pool (DATABASE_WRITE_URL overrides)
    database_read_url: str = ""  # ai_readonly role — manual/analytics only; no pool uses it
    database_write_url: str = ""  # app_user role (read + audit writes)
    admin_database_url: str = ""  # app_admin role — cross-tenant pool (RLS admin policy)
    scraper_database_url: str = ""  # scraper_user role (threat_intel writes)

    gemini_api_key: str = ""
    encryption_key: str = ""
    # S5: during a key rotation, the key that was ENCRYPTION_KEY before. Read-only; remove it
    # once scripts/reencrypt.py has moved every row to the current key.
    encryption_key_previous: str = ""
    # S5b: db_admin DSN, set only on the one-off `reencrypt` compose service; the app never uses it.
    migrate_database_url: str = ""
    allow_insecure_local: bool = False
    # S8: Ed25519 public keys that may sign per-request service tokens, "kid=base64(raw 32 bytes)"
    # comma-separated (two entries during a rotation overlap). Public keys only: this service
    # can verify tokens but never mint them. Empty = token auth off (legacy key only).
    service_token_public_keys: str = ""
    # S8: HMAC secret for the one call that goes the other way (FastAPI -> web, report-ready email).
    # Same value as the web app's INTERNAL_CALLBACK_SECRET. It can only trigger that email.
    internal_callback_secret: str = ""
    service_token_issuer: str = "raivan-web"  # noqa: S105 - not a secret
    service_token_audience: str = "ai-service"  # noqa: S105 - not a secret
    service_token_max_ttl_seconds: int = 60
    service_token_leeway_seconds: int = 5
    dev_bypass_session_check: bool = False
    # Local development only: "fake" makes no Gemini calls, "flash" uses the cheap
    # model for all generation. Production must stay "live" (enforced below).
    ai_mode: Literal["live", "flash", "fake"] = "live"

    gemini_region: str = "asia-south1"
    # Internal address of the web app, used to announce finished reports.
    web_internal_url: str = ""
    admin_email: str = ""
    news_api_key: str = ""

    # Error reporting; empty DSN = off (see monitoring.py)
    sentry_dsn: str = ""
    sentry_environment: str = "production"

    # Better Stack heartbeat URLs (secret token inside; never log). Empty = off.
    heartbeat_url_scraper: str = ""
    heartbeat_url_newsletter: str = ""
    heartbeat_url_briefing: str = ""

    ai_rate_limit_seconds: int = 15
    max_sessions_per_user_per_month: int = 3
    embedding_dimensions: int = 3072
    embedding_chunk_tokens: int = 400
    embedding_overlap_tokens: int = 50
    embedding_model: str = "models/gemini-embedding-2"
    generation_model_fast: str = "models/gemini-2.5-flash"
    generation_model_pro: str = "models/gemini-2.5-pro"
    cpp_retrieval_top_k: int = 3
    newsletter_quality_threshold: float = 0.6
    newsletter_max_articles: int = 15

    model_config = {"env_file": ".env", "extra": "ignore"}

    def get_read_url(self) -> str:
        """Get URL for read-only queries (SELECT only)."""
        return self.database_read_url or self.database_url

    def get_write_url(self) -> str:
        """Get URL for write queries (INSERT/UPDATE/DELETE)."""
        return self.database_write_url or self.database_url

    def get_admin_url(self) -> str:
        """Get URL for cross-tenant work (admin-regenerate, startup recovery)."""
        return self.admin_database_url

    def get_scraper_url(self) -> str:
        """Get URL for scraper (threat_intel writes)."""
        return self.scraper_database_url or self.database_write_url or self.database_url


def get_settings() -> Settings:
    settings = Settings()
    if not settings.allow_insecure_local:
        missing = [v.upper() for v in _REQUIRED_IN_PROD if not getattr(settings, v)]
        if missing:
            raise RuntimeError(
                f"Missing required environment variables: {', '.join(missing)}. "
                "Set ALLOW_INSECURE_LOCAL=true only for local development."
            )
        if settings.ai_mode != "live":
            raise RuntimeError(
                f"AI_MODE={settings.ai_mode} is for local development only. "
                "A client must never receive a placeholder or downgraded report."
            )
    return settings


# CPP Domain constants — SSOT, shared with frontend via API
CPP_DOMAINS = {
    "CPP-01": "Physical Security",
    "CPP-02": "Business Principles",
    "CPP-03": "Crisis Management",
    "CPP-04": "Investigations",
    "CPP-05": "Information Security",
    "CPP-06": "Personnel Security",
    "CPP-07": "Security Management",
}

SEVERITY_ORDER = ["critical", "high", "medium", "low"]

TRACK_HNI = "hni"
TRACK_ENTERPRISE = "enterprise"
