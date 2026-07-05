"""Unit tests for Luhn utilities."""

from scayid.utils.luhn import generate_luhn_valid, is_luhn_valid, luhn_checksum


def test_luhn_checksum_known_value() -> None:
    assert luhn_checksum("7992739871") == 3


def test_is_luhn_valid_visa_like_number() -> None:
    number = generate_luhn_valid("4", 16)
    assert is_luhn_valid(number)


def test_generate_luhn_valid_lengths() -> None:
    amex = generate_luhn_valid("34", 15)
    assert len(amex) == 15
    assert is_luhn_valid(amex)

    visa = generate_luhn_valid("4", 16)
    assert len(visa) == 16
    assert is_luhn_valid(visa)
