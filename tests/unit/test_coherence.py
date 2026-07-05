"""Unit tests for coherence engine."""

from scayid.core.intelligence.coherence import CoherenceEngine
from scayid.core.models.identity import (
    ContactInfo,
    DigitalFootprint,
    EmploymentInfo,
    FinancialInfo,
    Identity,
    OnlinePresence,
    PersonalInfo,
    Preferences,
    SecurityInfo,
)


def _identity(profession: str, salary: str, industry: str, company_size: str) -> Identity:
    return Identity(
        personal=PersonalInfo(name="Test User", gender="male", birthday="01/01/1990"),
        contact=ContactInfo(
            street="1 Main St",
            country="US",
            telephone="555-0100",
            mobile="555-0101",
            email="test@example.com",
        ),
        employment=EmploymentInfo(
            occupation=profession,
            monthly_salary=salary,
            industry=industry,
            company_size=company_size,
        ),
        financial=FinancialInfo(),
        security=SecurityInfo(),
        digital=DigitalFootprint(),
        online=OnlinePresence(),
        preferences=Preferences(),
    )


def test_profile_for_cybersecurity_engineer() -> None:
    engine = CoherenceEngine()
    profile = engine.profile_for("Cybersecurity Engineer")
    assert profile["employment_status"] == "Employed"


def test_coherence_score_higher_for_matching_salary() -> None:
    engine = CoherenceEngine()
    good = _identity("Cybersecurity Engineer", "$10,000.00", "Technology", "51-200")
    bad = _identity("Cybersecurity Engineer", "$500.00", "Education", "1-10")
    assert engine.coherence_score(good) > engine.coherence_score(bad)
