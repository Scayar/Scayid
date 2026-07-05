"""Unit tests for Faker provider."""

from scayid.core.providers.faker_provider import FakerProvider


def test_generate_basic_identity() -> None:
    identity = FakerProvider().generate(seed=123)
    assert identity.name
    assert identity.contact.email
    assert identity.employment.occupation
    assert identity.financial.credit_card_number


def test_seeded_generation_is_deterministic() -> None:
    first = FakerProvider().generate(seed=999, gender="male", nationality="US")
    second = FakerProvider().generate(seed=999, gender="male", nationality="US")
    assert first.name == second.name
    assert first.contact.email == second.contact.email


def test_gender_filter() -> None:
    identity = FakerProvider().generate(seed=7, gender="female")
    assert identity.personal.gender in {"female", "unknown"}
