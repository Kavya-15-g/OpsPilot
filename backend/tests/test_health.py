from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from app.main import app, Base, engine


def test_root_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to OpsPilot",
        "status": "running"
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_database_health_endpoint(client, monkeypatch):
    mock_connection = MagicMock()
    mock_context = MagicMock()

    mock_context.__enter__.return_value = mock_connection

    monkeypatch.setattr(
        "app.main.engine.connect",
        lambda: mock_context
    )

    response = client.get("/health/database")

    assert response.status_code == 200
    assert response.json()["database"] == "PostgreSQL"

    mock_connection.execute.assert_called_once()


def test_application_lifespan(monkeypatch):
    mock_create_all = MagicMock()

    monkeypatch.setattr(
        Base.metadata,
        "create_all",
        mock_create_all
    )

    # Entering TestClient's context starts the application lifespan.
    with TestClient(app):
        pass

    mock_create_all.assert_called_once_with(bind=engine)
