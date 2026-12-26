import pytest
from fastapi.testclient import TestClient

from app import config
from app.main import app


@pytest.fixture
def istemci(tmp_path, monkeypatch):
    """Her test kendi boş veritabanıyla başlar; gerçek defterine dokunmaz."""
    monkeypatch.setattr(config, "VERITABANI_YOLU", str(tmp_path / "test.db"))
    monkeypatch.setattr(config, "GEMINI_API_KEY", "")
    monkeypatch.setattr(config, "AYLIK_LIMIT_TL", 1000)
    with TestClient(app) as c:
        yield c
