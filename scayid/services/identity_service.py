"""Main identity orchestration service."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from scayid.config.settings import settings
from scayid.core.exceptions import ProviderError
from scayid.core.models.identity import Identity
from scayid.core.providers.faker_provider import FakerProvider
from scayid.core.providers.scraper_provider import ScraperProvider
from scayid.export.csv_exporter import CsvExporter
from scayid.export.html_exporter import HtmlExporter
from scayid.export.json_exporter import JsonExporter
from scayid.export.qr_exporter import QrExporter
from scayid.export.txt_exporter import TxtExporter
from scayid.export.vcard_exporter import VcardExporter
from scayid.services.avatar_service import AvatarService
from scayid.utils.paths import ensure_output_dir, sanitize_name


@dataclass
class ExportConfig:
    formats: list[str] = field(default_factory=lambda: ["txt", "html", "vcf", "qr"])
    output_dir: Path = field(default_factory=lambda: settings.default_output_dir)
    include_avatar: bool = False
    theme: str = "hacker"
    offline: bool = False


@dataclass
class ExportResult:
    identity: Identity
    output_dir: Path
    files: list[Path] = field(default_factory=list)


class IdentityService:
    """High-level API for generating and exporting identities."""

    def __init__(self, source: Literal["faker", "web"] = "faker") -> None:
        self.source = source
        self._providers = {
            "faker": FakerProvider(),
            "web": ScraperProvider(),
        }

    def generate(
        self,
        *,
        gender: str | None = None,
        nationality: str | None = None,
        profession: str | None = None,
        seed: int | None = None,
        source: str | None = None,
        max_retries: int | None = None,
    ) -> Identity:
        provider_name = source or self.source
        provider = self._providers.get(provider_name)
        if provider is None:
            raise ProviderError(f"Unknown provider: {provider_name}")

        return provider.generate(
            gender=gender,
            nationality=nationality,
            profession=profession,
            seed=seed,
            max_retries=max_retries or settings.max_retries,
        )

    def export(self, identity: Identity, config: ExportConfig | None = None) -> ExportResult:
        config = config or ExportConfig()
        stem = sanitize_name(identity.name)
        output_dir = ensure_output_dir(config.output_dir, identity.name)
        files: list[Path] = []

        format_map = {
            "txt": TxtExporter(),
            "json": JsonExporter(),
            "csv": CsvExporter(),
            "html": HtmlExporter(theme=config.theme),
        }

        vcard_content = ""
        for fmt in config.formats:
            if fmt in format_map:
                exporter = format_map[fmt]
                if fmt == "html":
                    profile_pic_name = f"{stem}_profile.png" if config.include_avatar else None
                    files.extend(
                        exporter.export(  # type: ignore[union-attr]
                            identity,
                            output_dir,
                            stem,
                            profile_pic=profile_pic_name,
                        )
                    )
                else:
                    files.extend(exporter.export(identity, output_dir, stem))  # type: ignore[union-attr]

        if "vcf" in config.formats or "qr" in config.formats:
            vcard_exporter = VcardExporter()
            vcard_paths, vcard_content = vcard_exporter.export(identity, output_dir, stem)
            if "vcf" in config.formats:
                files.extend(vcard_paths)

        if "qr" in config.formats and vcard_content:
            qr_exporter = QrExporter()
            files.extend(qr_exporter.export_vcard(vcard_content, output_dir, stem))

        if config.include_avatar:
            avatar = AvatarService(offline=config.offline)
            avatar_path = avatar.generate(identity, output_dir, stem)
            if avatar_path:
                files.append(avatar_path)
                if "html" in config.formats:
                    html_exporter = HtmlExporter(theme=config.theme)
                    html_files = html_exporter.export(
                        identity,
                        output_dir,
                        stem,
                        profile_pic=f"{stem}_profile.png",
                    )
                    files = [f for f in files if not str(f).endswith(".html")] + html_files

        return ExportResult(identity=identity, output_dir=output_dir, files=files)

    def generate_and_export(
        self,
        *,
        gender: str | None = None,
        nationality: str | None = None,
        profession: str | None = None,
        seed: int | None = None,
        source: str | None = None,
        config: ExportConfig | None = None,
    ) -> ExportResult:
        identity = self.generate(
            gender=gender,
            nationality=nationality,
            profession=profession,
            seed=seed,
            source=source,
        )
        return self.export(identity, config)

    def batch_generate(
        self,
        count: int,
        *,
        gender: str | None = None,
        nationality: str | None = None,
        profession: str | None = None,
        base_seed: int | None = None,
        config: ExportConfig | None = None,
    ) -> list[ExportResult]:
        results: list[ExportResult] = []
        for index in range(count):
            seed = base_seed + index if base_seed is not None else None
            identity = self.generate(
                gender=gender,
                nationality=nationality,
                profession=profession,
                seed=seed,
            )
            results.append(self.export(identity, config))
        return results
