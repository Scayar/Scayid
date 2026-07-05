"""Unit tests for validators."""

from scayid.core.validators.gender import normalize_gender, validate_gender_match
from scayid.core.validators.nationality import locales_for_country, normalize_country


def test_normalize_gender() -> None:
    assert normalize_gender("Male") == "male"
    assert normalize_gender("f") == "female"


def test_validate_gender_match() -> None:
    assert validate_gender_match("male", "male")
    assert validate_gender_match("unknown", "female")


def test_normalize_country_aliases() -> None:
    assert normalize_country("USA") == "US"
    assert normalize_country("United Kingdom") == "GB"


def test_locales_for_country() -> None:
    assert "en_US" in locales_for_country("US")
    assert locales_for_country("ZZ") == ["en_US"]
