"""QR code exporter."""

from __future__ import annotations

from pathlib import Path

import qrcode

from scayid.export.base import Exporter


class QrExporter(Exporter):
    def export_vcard(self, vcard_content: str, output_dir: Path, stem: str) -> list[Path]:
        path = output_dir / f"{stem}_qr.png"
        image = qrcode.make(vcard_content)
        image.save(path)
        return [path]

    def export(self, identity: object, output_dir: Path, stem: str) -> list[Path]:
        raise NotImplementedError("Use export_vcard with vCard content")
