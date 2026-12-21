"""Behavior tests for application configuration helpers."""

from datetime import datetime, timedelta, timezone

import pytest

from utility.setting import Setting


def test_setting_reads_openrouter_key_from_environment(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-openrouter-key")

    assert Setting().API_KEY_AI == "test-openrouter-key"


def test_setting_does_not_require_openrouter_key(monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)

    assert Setting().API_KEY_AI is None


@pytest.mark.parametrize("how_long", [None, "not-a-number"])
def test_session_expiry_rejects_missing_or_invalid_duration(how_long):
    setting = Setting()

    if how_long is None:
        assert setting.is_session_expired(datetime.now(timezone.utc), how_long) is True
    else:
        with pytest.raises(ValueError, match="numeric number of days"):
            setting.is_session_expired(datetime.now(timezone.utc), how_long)


def test_session_expiry_handles_naive_and_aware_timestamps():
    setting = Setting()
    now = datetime.now(timezone.utc)

    assert setting.is_session_expired(now - timedelta(days=8), 7) is True
    assert setting.is_session_expired(now - timedelta(days=1), 7) is False
    assert setting.is_session_expired((now - timedelta(days=8)).replace(tzinfo=None), 7) is True


def test_generated_id_has_requested_length_and_allowed_characters():
    setting = Setting()
    generated = setting.ID(24)
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")

    assert len(generated) == 24
    assert set(generated) <= allowed
