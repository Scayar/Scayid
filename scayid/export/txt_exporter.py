"""Plain text exporter."""

from __future__ import annotations

from pathlib import Path

from scayid.core.models.identity import Identity
from scayid.export.base import Exporter


class TxtExporter(Exporter):
    def export(self, identity: Identity, output_dir: Path, stem: str) -> list[Path]:
        path = output_dir / f"{stem}.txt"
        lines = [f"Scayid Identity Profile: {identity.name}", "=" * 50, ""]
        for section, fields in identity.sections_for_display():
            lines.append(section)
            lines.append("-" * len(section))
            for label, value in fields:
                lines.append(f"{label}: {value}")
            lines.append("")
        if identity.score:
            lines.append("Scoring")
            lines.append("-------")
            lines.append(f"Completeness: {identity.score.completeness}%")
            lines.append(f"Coherence: {identity.score.coherence}%")
            lines.append(f"Realism: {identity.score.realism}%")
            lines.append(f"Threat Level: {identity.score.threat_level}")
        path.write_text("\n".join(lines), encoding="utf-8")
        return [path]
