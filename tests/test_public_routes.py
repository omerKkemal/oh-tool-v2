"""Route-level tests for public-session behavior."""

import view.public as public_module


def test_validate_session_cookie_accepts_matching_cookies(client, monkeypatch):
    monkeypatch.setattr(public_module, "SESSION", lambda *args: True)
    client.set_cookie("email", "user@example.com")
    client.set_cookie("session_id", "valid-session")

    response = client.get("/session/validate")

    assert response.status_code == 200
    assert response.get_json() == {"valid": True}


def test_validate_session_cookie_rejects_missing_cookie(client):
    response = client.get("/session/validate")

    assert response.status_code == 200
    assert response.get_json() == {"valid": False}
