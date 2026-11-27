"""FastAPI /health: 200 only when the database answers; uptime monitors alert on 503."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from main import app


class _Conn:
    def __init__(self, ok: bool) -> None:
        self.ok = ok

    async def fetchval(self, query: str) -> int:
        if not self.ok:
            raise ConnectionError("db down")
        return 1


class _Pool:
    def __init__(self, ok: bool) -> None:
        self.conn = _Conn(ok)

    def acquire(self) -> "_Pool":
        return self

    async def __aenter__(self) -> _Conn:
        return self.conn

    async def __aexit__(self, *exc: object) -> None:
        return None


@pytest.fixture
def client_with_db(request: pytest.FixtureRequest) -> Iterator[TestClient]:
    saved = getattr(app.state, "pool", None)
    app.state.pool = _Pool(ok=request.param)
    yield TestClient(app)
    app.state.pool = saved


@pytest.mark.parametrize("client_with_db", [True], indirect=True)
def test_health_is_ok_when_the_database_answers(client_with_db: TestClient) -> None:
    response = client_with_db.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "raivan-ai"}


@pytest.mark.parametrize("client_with_db", [False], indirect=True)
def test_health_is_503_when_the_database_is_down(client_with_db: TestClient) -> None:
    response = client_with_db.get("/health")
    assert response.status_code == 503
    # No error detail: /health is unauthenticated.
    assert response.json() == {"status": "unhealthy", "service": "raivan-ai"}


def test_health_endpoint_rejects_post() -> None:
    assert TestClient(app).post("/health").status_code == 405
