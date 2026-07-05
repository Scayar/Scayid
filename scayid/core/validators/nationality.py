"""Nationality and locale helpers."""

from __future__ import annotations

from scayid.config.locales.rules import COUNTRY_LOCALES, DEFAULT_LOCALES


def normalize_country(nationality: str | None) -> str | None:
    if not nationality:
        return None
    value = nationality.strip().upper()
    aliases = {
        "UNITED STATES": "US",
        "USA": "US",
        "UNITED KINGDOM": "GB",
        "SAUDI ARABIA": "SA",
        "UAE": "AE",
    }
    return aliases.get(value, value)


def locales_for_country(country_code: str | None) -> list[str]:
    if not country_code:
        return DEFAULT_LOCALES
    return COUNTRY_LOCALES.get(country_code.upper(), DEFAULT_LOCALES)
