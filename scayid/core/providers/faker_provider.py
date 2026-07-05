"""Primary Faker-based identity provider."""

from __future__ import annotations

import random
from datetime import date

import gender_guesser.detector as gender_detector
from faker import Faker

from scayid.config.locales.rules import DEFAULT_LOCALES, ZODIAC_SIGNS
from scayid.core.generators.digital import DigitalGenerator
from scayid.core.generators.financial import FinancialGenerator
from scayid.core.generators.personality import PersonalityGenerator
from scayid.core.intelligence.coherence import CoherenceEngine
from scayid.core.intelligence.scoring import ScoringEngine
from scayid.core.models.identity import (
    ContactInfo,
    EmploymentInfo,
    Identity,
    PersonalInfo,
)
from scayid.core.providers.base import IdentityProvider
from scayid.core.validators.gender import normalize_gender, validate_gender_match
from scayid.core.validators.nationality import locales_for_country, normalize_country


class FakerProvider(IdentityProvider):
    """Generate identities locally using Faker."""

    def __init__(self) -> None:
        self._coherence = CoherenceEngine()
        self._scoring = ScoringEngine()
        self._financial = FinancialGenerator()
        self._digital = DigitalGenerator()
        self._personality = PersonalityGenerator()

    @property
    def name(self) -> str:
        return "faker"

    def _make_rng(self, seed: int | None) -> random.Random:
        return random.Random(seed)

    def _make_faker(self, locales: list[str], seed: int | None) -> Faker:
        fake = Faker(locales)
        if seed is not None:
            Faker.seed(seed)
            fake.seed_instance(seed)
        return fake

    def _detect_gender(self, first_name: str) -> str:
        detector = gender_detector.Detector(case_sensitive=False)
        result = detector.get_gender(first_name)
        if result in ("male", "mostly_male"):
            return "male"
        if result in ("female", "mostly_female"):
            return "female"
        return "unknown"

    def _zodiac_for_date(self, birth_date: date) -> str:
        return ZODIAC_SIGNS[birth_date.month % 12]

    def generate(
        self,
        *,
        gender: str | None = None,
        nationality: str | None = None,
        profession: str | None = None,
        seed: int | None = None,
        max_retries: int = 5,
    ) -> Identity:
        country = normalize_country(nationality)
        locales = locales_for_country(country) if country else DEFAULT_LOCALES
        target_gender = normalize_gender(gender)
        rng = self._make_rng(seed)

        for attempt in range(max_retries):
            attempt_seed = seed + attempt if seed is not None else None
            fake = self._make_faker(locales, attempt_seed)

            if target_gender == "male":
                first = fake.first_name_male()
                last = fake.last_name()
            elif target_gender == "female":
                first = fake.first_name_female()
                last = fake.last_name()
            else:
                first = fake.first_name()
                last = fake.last_name()

            full_name = f"{first} {last}"
            detected = self._detect_gender(first)
            if not validate_gender_match(detected, target_gender):
                continue

            birth_date = fake.date_of_birth(minimum_age=18, maximum_age=65)
            email_local = f"{first}.{last}".lower().replace("'", "")
            email = f"{email_local}@{fake.free_email_domain()}"

            occupation = profession or fake.job()
            profile = self._coherence.profile_for(occupation)
            employment = self._coherence.build_employment(occupation, profile, rng)
            if profession:
                employment.occupation = profession

            financial, security = self._financial.generate(email, rng)
            digital, online = self._digital.generate(rng)
            preferences = self._personality.generate(rng, profile.get("interests", []))  # type: ignore[arg-type]

            identity = Identity(
                personal=PersonalInfo(
                    name=full_name,
                    gender=detected,
                    birthday=birth_date.strftime("%m/%d/%Y"),
                    zodiac=self._zodiac_for_date(birth_date),
                    race=fake.word().title(),
                    height=f"{rng.randint(150, 200)} cm",
                    weight=f"{rng.randint(50, 110)} kg",
                    hair_color=rng.choice(["Black", "Brown", "Blonde", "Red", "Gray"]),
                    blood_type=rng.choice(["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]),
                    civil_status=rng.choice(["Single", "Married", "Divorced"]),
                    educational_background=rng.choice(
                        ["High School", "Bachelor's Degree", "Master's Degree", "PhD"]
                    ),
                    disease_history="None",
                    mother_maiden_name=fake.last_name(),
                    family_members=str(rng.randint(1, 6)),
                    personality=rng.choice(["Introvert", "Extrovert", "Ambivert"]),
                    personal_style=rng.choice(["Casual", "Professional", "Techwear", "Minimalist"]),
                    language=fake.language_name() if hasattr(fake, "language_name") else "English",
                ),
                contact=ContactInfo(
                    street=fake.street_address(),
                    city=fake.city(),
                    state=fake.state() if hasattr(fake, "state") else "",
                    postal_code=fake.postcode(),
                    country=country or fake.country(),
                    country_code=country or "US",
                    geo_coordinates=f"{fake.latitude()}, {fake.longitude()}",
                    timezone=fake.timezone() if hasattr(fake, "timezone") else "UTC",
                    telephone=fake.phone_number(),
                    mobile=fake.phone_number(),
                    email=email,
                    website=f"https://{email_local}.example.com",
                ),
                employment=employment,
                financial=financial,
                security=security,
                digital=digital,
                online=online,
                preferences=preferences,
                source=self.name,
                seed=seed,
            )
            identity.score = self._scoring.score(identity)
            return identity

        fake = self._make_faker(DEFAULT_LOCALES, seed)
        fallback_name = f"Agent {rng.randint(1000, 9999)}"
        financial, security = self._financial.generate("agent@example.com", rng)
        digital, online = self._digital.generate(rng)
        preferences = self._personality.generate(rng)
        identity = Identity(
            personal=PersonalInfo(
                name=fallback_name,
                gender=target_gender or "unknown",
                birthday=fake.date_of_birth(minimum_age=18, maximum_age=65).strftime("%m/%d/%Y"),
                zodiac=rng.choice(ZODIAC_SIGNS),
            ),
            contact=ContactInfo(
                street=fake.street_address(),
                city=fake.city(),
                country=country or "Unknown",
                country_code=country or "US",
                telephone=fake.phone_number(),
                mobile=fake.phone_number(),
                email="agent@example.com",
            ),
            employment=EmploymentInfo(occupation=profession or fake.job()),
            financial=financial,
            security=security,
            digital=digital,
            online=online,
            preferences=preferences,
            source=self.name,
            seed=seed,
        )
        identity.score = self._scoring.score(identity)
        return identity
