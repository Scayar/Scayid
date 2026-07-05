"""Identity data providers."""

from scayid.core.providers.base import IdentityProvider
from scayid.core.providers.faker_provider import FakerProvider
from scayid.core.providers.scraper_provider import ScraperProvider

__all__ = ["IdentityProvider", "FakerProvider", "ScraperProvider"]
