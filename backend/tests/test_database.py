import pytest
from unittest.mock import MagicMock

from app import database


def test_get_db_creates_and_closes_session(monkeypatch):
    mock_session = MagicMock()

    monkeypatch.setattr(
        database,
        "SessionLocal",
        lambda: mock_session
    )

    db_generator = database.get_db()

    # Verify that the session is created and returned.
    db = next(db_generator)
    assert db is mock_session

    # Complete the generator and trigger its finally block.
    with pytest.raises(StopIteration):
        next(db_generator)

    mock_session.close.assert_called_once()
