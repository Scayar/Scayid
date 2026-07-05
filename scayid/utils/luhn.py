"""Luhn algorithm utilities for credit card number generation."""

from __future__ import annotations

import random
import string


def luhn_checksum(partial: str) -> int:
    """Return the Luhn check digit for a partial card number."""
    digits = [int(d) for d in partial if d.isdigit()]
    total = 0
    for index, digit in enumerate(reversed(digits), start=1):
        if index % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return (10 - (total % 10)) % 10


def is_luhn_valid(number: str) -> bool:
    """Validate a card number using the Luhn algorithm."""
    digits = [int(d) for d in number if d.isdigit()]
    if len(digits) < 2:
        return False
    total = 0
    for index, digit in enumerate(reversed(digits), start=1):
        if index % 2 == 0:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0


def generate_luhn_valid(prefix: str, total_length: int) -> str:
    """Generate a Luhn-valid card number with the given prefix and length."""
    body_length = total_length - len(prefix) - 1
    if body_length < 0:
        raise ValueError("Prefix is too long for the requested card length")

    body = "".join(random.choices(string.digits, k=body_length))
    partial = prefix + body
    check_digit = luhn_checksum(partial)
    return partial + str(check_digit)
