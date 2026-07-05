"""JSON exporter."""

from __future__ import annotations

import json
from pathlib import Path

from scayid.core.models.identity import Identity
from scayid.export.base import Exporter


class JsonExporter(Exporter):
    def export(self, identity: Identity, output_dir: Path, stem: str) -> list[Path]:
        path = output_dir / f"{stem}.json"
        payload = identity.model_dump(mode="json")
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return [path]
