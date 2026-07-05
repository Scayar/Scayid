"""Pydantic models representing a complete synthetic identity."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class PersonalInfo(BaseModel):
    name: str
    gender: str
    birthday: str
    zodiac: str = ""
    race: str = ""
    height: str = ""
    weight: str = ""
    hair_color: str = ""
    blood_type: str = ""
    civil_status: str = ""
    educational_background: str = ""
    disease_history: str = ""
    mother_maiden_name: str = ""
    family_members: str = ""
    personality: str = ""
    personal_style: str = ""
    language: str = "English"


class ContactInfo(BaseModel):
    street: str
    city: str = ""
    state: str = ""
    postal_code: str = ""
    country: str
    country_code: str = ""
    geo_coordinates: str = ""
    timezone: str = ""
    telephone: str
    mobile: str
    email: str
    website: str = ""


class EmploymentInfo(BaseModel):
    employment_status: str = "Employed"
    monthly_salary: str = ""
    occupation: str = ""
    company_name: str = ""
    company_size: str = ""
    industry: str = ""


class FinancialInfo(BaseModel):
    credit_card_type: str = ""
    credit_card_number: str = ""
    cvv2: str = ""
    expires: str = ""
    paypal: str = ""
    western_union_mtcn: str = ""
    moneygram_mtcn: str = ""
    account_balance: str = ""
    preferred_payment: str = ""


class SecurityInfo(BaseModel):
    social_security: str = ""
    passport: str = ""
    driver_license: str = ""
    car_license_plate: str = ""
    vehicle: str = ""
    security_question: str = ""
    security_answer: str = ""


class DigitalFootprint(BaseModel):
    browser_user_agent: str = ""
    system: str = ""
    guid: str = ""
    register_time: str = ""
    register_ip: str = ""
    ups_tracking: str = ""


class OnlinePresence(BaseModel):
    online_status: str = "Online"
    online_signature: str = ""
    online_biography: str = ""
    points: str = ""
    level: str = ""
    number_of_comments: str = ""
    posted_articles: str = ""
    friends: str = ""
    verified_status: str = "Unverified"


class Preferences(BaseModel):
    interest: str = ""
    favorite_color: str = ""
    favorite_movie: str = ""
    favorite_music: str = ""
    favorite_song: str = ""
    favorite_book: str = ""
    favorite_sports: str = ""
    favorite_tv: str = ""
    favorite_movie_star: str = ""
    favorite_singer: str = ""
    favorite_food: str = ""


class IdentityScore(BaseModel):
    completeness: int = Field(ge=0, le=100)
    coherence: int = Field(ge=0, le=100)
    realism: int = Field(ge=0, le=100)
    threat_level: str = "LOW"


class Identity(BaseModel):
    personal: PersonalInfo
    contact: ContactInfo
    employment: EmploymentInfo
    financial: FinancialInfo
    security: SecurityInfo
    digital: DigitalFootprint
    online: OnlinePresence
    preferences: Preferences
    score: IdentityScore | None = None
    source: str = "faker"
    seed: int | None = None

    @property
    def name(self) -> str:
        return self.personal.name

    def to_flat_dict(self) -> dict[str, Any]:
        """Flatten nested models into a single dictionary."""
        result: dict[str, Any] = {}
        for section in (
            self.personal,
            self.contact,
            self.employment,
            self.financial,
            self.security,
            self.digital,
            self.online,
            self.preferences,
        ):
            result.update(section.model_dump())
        if self.score:
            result["completeness"] = self.score.completeness
            result["coherence"] = self.score.coherence
            result["realism"] = self.score.realism
            result["threat_level"] = self.score.threat_level
        result["source"] = self.source
        if self.seed is not None:
            result["seed"] = self.seed
        return result

    def sections_for_display(self) -> list[tuple[str, list[tuple[str, str]]]]:
        """Return labeled sections for CLI/HTML rendering."""
        data = self.to_flat_dict()
        mapping: list[tuple[str, list[tuple[str, str]]]] = [
            (
                "Personal Info",
                [
                    ("Name", "name"),
                    ("Gender", "gender"),
                    ("Birthday", "birthday"),
                    ("Zodiac", "zodiac"),
                    ("Country", "country"),
                    ("Height", "height"),
                    ("Weight", "weight"),
                    ("Blood Type", "blood_type"),
                ],
            ),
            (
                "Contact",
                [
                    ("Phone", "telephone"),
                    ("Mobile", "mobile"),
                    ("Email", "email"),
                    ("Street", "street"),
                    ("City", "city"),
                    ("Timezone", "timezone"),
                ],
            ),
            (
                "Employment",
                [
                    ("Profession", "occupation"),
                    ("Company", "company_name"),
                    ("Industry", "industry"),
                    ("Salary", "monthly_salary"),
                ],
            ),
            (
                "Security & Financial",
                [
                    ("Credit Card", "credit_card_number"),
                    ("PayPal", "paypal"),
                    ("SSN", "social_security"),
                    ("Passport", "passport"),
                    ("Driver License", "driver_license"),
                ],
            ),
            (
                "Digital",
                [
                    ("User Agent", "browser_user_agent"),
                    ("System", "system"),
                    ("Register IP", "register_ip"),
                    ("Interest", "interest"),
                ],
            ),
        ]
        return [
            (title, [(label, data.get(key, "—") or "—") for label, key in fields])
            for title, fields in mapping
        ]
