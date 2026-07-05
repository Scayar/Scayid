"""Base exporter interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scayid.core.models.identity import Identity


@dataclass
class ExportResult:
    output_dir: Path
    files: list[Path] = field(default_factory=list)
    vcard_content: str = ""


class Exporter(ABC):
    """Abstract exporter."""

    @abstractmethod
    def export(self, identity: Identity, output_dir: Path, stem: str) -> list[Path]:
        """Export identity data and return created file paths."""
