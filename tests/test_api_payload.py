"""Unit tests for encrypted API payload helpers."""

import pytest

from api.api import decrypt_payload, encrypt_payload


def test_payload_round_trip():
    payload = {"token": "test-token", "command": "whoami", "count": 3}

    assert decrypt_payload(encrypt_payload(payload)) == payload


def test_tampered_payload_is_rejected():
    encrypted = encrypt_payload({"message": "original"})
    encrypted["ciphertext"] = "AAAA"

    with pytest.raises(Exception):
        decrypt_payload(encrypted)
