"""CSV exporter."""

from __future__ import annotations

import csv
from pathlib import Path

from scayid.core.models.identity import Identity
from scayid.export.base import Exporter


class CsvExporter(Exporter):
    def export(self, identity: Identity, output_dir: Path, stem: str) -> list[Path]:
        path = output_dir / f"{stem}.csv"
        data = identity.to_flat_dict()
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(data.keys()))
            writer.writeheader()
            writer.writerow(data)
        return [path]
