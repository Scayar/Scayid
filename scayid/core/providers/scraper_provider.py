"""Optional web scraper provider (fallback/legacy source)."""

from __future__ import annotations

import random
import time

import requests
from bs4 import BeautifulSoup

from scayid.config.settings import settings
from scayid.core.exceptions import ProviderError
from scayid.core.models.identity import (
    ContactInfo,
    EmploymentInfo,
    Identity,
    PersonalInfo,
)
from scayid.core.providers.base import IdentityProvider
from scayid.core.providers.faker_provider import FakerProvider


class ScraperProvider(IdentityProvider):
    """Fetch identity data from fakepersongenerator.com with Faker fallback."""

    URL = "https://www.fakepersongenerator.com/Index/generate"
    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        ),
        "Referer": "https://www.fakepersongenerator.com/",
    }

    def __init__(self) -> None:
        self._fallback = FakerProvider()

    @property
    def name(self) -> str:
        return "web"

    def _strip_value(self, html: str) -> str:
        if 'value="' in html:
            start = html.index('value="') + 7
            end = html.index('"/>', start) if '"/>' in html[start:] else len(html)
            return html[start:end]
        if "<p>" in html:
            start = html.index("<p>") + 3
            end = html.index("</p>", start)
            return html[start:end]
        return html

    def _parse_page(self, page: str) -> dict[str, str]:
        soup = BeautifulSoup(page, "html.parser")
        person_data: dict[str, str] = {}

        name_el = soup.select_one(".click")
        if not name_el or not name_el.string:
            raise ProviderError("No name found in scraped page")
        person_data["name"] = name_el.string.strip()

        data_raw = str(soup.select(".col-md-8"))
        categories = soup.select(".info-title")
        details = soup.select(".info-detail")

        index = data_raw.find("<p")
        while index != -1:
            next_index = data_raw.find("<p", index + 1)
            if next_index != -1:
                chunk = data_raw[index + 3 : next_index - 4]
            else:
                chunk = data_raw[index + 3 :]
            chunk = chunk.replace("<b>", "").replace("</b>", "").replace('title="test">', "")
            if ":" in chunk:
                key, value = chunk.split(":", 1)
                person_data[key.strip()] = value.strip()
            index = next_index

        for idx, detail in enumerate(details):
            cat = categories[idx].get_text(strip=True) if idx < len(categories) else f"field_{idx}"
            person_data[cat] = self._strip_value(str(detail))

        return person_data

    def generate(
        self,
        *,
        gender: str | None = None,
        nationality: str | None = None,
        profession: str | None = None,
        seed: int | None = None,
        max_retries: int = 5,
    ) -> Identity:
        last_error: Exception | None = None
        for _ in range(max_retries):
            try:
                response = requests.post(
                    self.URL, headers=self.HEADERS, timeout=settings.request_timeout
                )
                page = requests.get(
                    response.url, headers=self.HEADERS, timeout=settings.request_timeout
                )
                if page.status_code != 200:
                    continue
                data = self._parse_page(page.text)
                country = data.get("Country", nationality or "Unknown")
                if nationality and country and not country.lower().startswith(nationality.lower()):
                    continue

                identity = Identity(
                    personal=PersonalInfo(
                        name=data.get("name", "Unknown"),
                        gender=gender or "unknown",
                        birthday=data.get("Birthday", ""),
                        zodiac=data.get("Starsign(Tropical Zodiac)", ""),
                        height=data.get("Height", ""),
                        weight=data.get("Weight", ""),
                        hair_color=data.get("Hair Color", ""),
                        blood_type=data.get("Blood Type", ""),
                        civil_status=data.get("Civil Status", ""),
                        educational_background=data.get("Educational Background", ""),
                        disease_history=data.get("Disease History", ""),
                        mother_maiden_name=data.get("Mother's Maiden Name", ""),
                        family_members=data.get("Family Members", ""),
                        personality=data.get("Personality", ""),
                        personal_style=data.get("Personal Style", ""),
                        language=data.get("Language", "English"),
                    ),
                    contact=ContactInfo(
                        street=data.get("Street", ""),
                        country=country,
                        country_code=data.get("Country Code", ""),
                        geo_coordinates=data.get("Geo coordinates", ""),
                        timezone=data.get("Timezone", ""),
                        telephone=data.get("Telephone", ""),
                        mobile=data.get("Mobile", ""),
                        email=data.get("Email", "unknown@example.com"),
                        website=data.get("Website", ""),
                    ),
                    employment=EmploymentInfo(
                        employment_status=data.get("Employment Status", "Employed"),
                        monthly_salary=data.get("Monthly Salary", ""),
                        occupation=profession or data.get("Occupation(Job Title)", ""),
                        company_name=data.get("Company Name", ""),
                        company_size=data.get("company_Size", ""),
                        industry=data.get("Industry", ""),
                    ),
                    financial=self._fallback._financial.generate(  # noqa: SLF001
                        data.get("Email", "unknown@example.com"),
                        random.Random(seed),
                    )[0],
                    security=self._fallback._financial.generate(  # noqa: SLF001
                        data.get("Email", "unknown@example.com"),
                        random.Random(seed),
                    )[1],
                    digital=self._fallback._digital.generate(random.Random(seed))[0],  # noqa: SLF001
                    online=self._fallback._digital.generate(random.Random(seed))[1],  # noqa: SLF001
                    preferences=self._fallback._personality.generate(random.Random(seed)),  # noqa: SLF001
                    source=self.name,
                    seed=seed,
                )
                identity.score = self._fallback._scoring.score(identity)  # noqa: SLF001
                return identity
            except (requests.RequestException, ProviderError, ValueError, IndexError) as exc:
                last_error = exc
                time.sleep(0.5)

        raise ProviderError(f"Web provider failed after {max_retries} attempts: {last_error}")
