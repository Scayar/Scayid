"""Provider interface for identity generation."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scayid.core.models.identity import Identity


class IdentityProvider(ABC):
    """Abstract base for identity data sources."""

    @abstractmethod
    def generate(
        self,
        *,
        gender: str | None = None,
        nationality: str | None = None,
        profession: str | None = None,
        seed: int | None = None,
        max_retries: int = 5,
    ) -> Identity:
        """Generate a complete identity."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Provider identifier."""
