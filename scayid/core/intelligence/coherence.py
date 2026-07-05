"""Coherence engine for realistic identity linking."""

from __future__ import annotations

import random

from scayid.config.locales.rules import DEFAULT_PROFILE, PROFESSION_PROFILES
from scayid.core.models.identity import EmploymentInfo, Identity


class CoherenceEngine:
    """Apply profession-aware coherence rules."""

    def profile_for(self, profession: str) -> dict[str, object]:
        for key, profile in PROFESSION_PROFILES.items():
            if key.lower() in profession.lower() or profession.lower() in key.lower():
                return profile
        return DEFAULT_PROFILE

    def build_employment(
        self,
        profession: str,
        profile: dict[str, object],
        rng: random.Random,
    ) -> EmploymentInfo:
        salary_range = profile.get("salary_range", (3000, 9000))
        assert isinstance(salary_range, tuple)
        low, high = salary_range
        salary = rng.randint(low, high)
        company_sizes = profile.get("company_sizes", ["11-50"])
        industries = profile.get("industries", ["Technology"])
        assert isinstance(company_sizes, list)
        assert isinstance(industries, list)

        return EmploymentInfo(
            employment_status=str(profile.get("employment_status", "Employed")),
            monthly_salary=f"${salary:,}.00",
            occupation=profession,
            company_name=rng.choice(
                ["NexaTech", "CyberForge", "DataPulse", "SecureNet", "CloudAxis", "Quantum Labs"]
            ),
            company_size=rng.choice(company_sizes),
            industry=rng.choice(industries),
        )

    def coherence_score(self, identity: Identity) -> int:
        profile = self.profile_for(identity.employment.occupation)
        score = 70
        salary_text = (
            identity.employment.monthly_salary.replace("$", "")
            .replace(",", "")
            .replace(".00", "")
        )
        try:
            salary = int(salary_text)
        except ValueError:
            salary = 0

        salary_range = profile.get("salary_range", (0, 99999))
        assert isinstance(salary_range, tuple)
        low, high = salary_range
        if low <= salary <= high:
            score += 15
        else:
            score -= 10

        if identity.employment.industry in profile.get("industries", []):  # type: ignore[operator]
            score += 10
        if identity.employment.company_size in profile.get("company_sizes", []):  # type: ignore[operator]
            score += 5

        return max(0, min(100, score))
