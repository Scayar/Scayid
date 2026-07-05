"""Integration tests for export pipeline."""

import json
from pathlib import Path

from scayid.core.providers.faker_provider import FakerProvider
from scayid.export.csv_exporter import CsvExporter
from scayid.export.html_exporter import HtmlExporter
from scayid.export.json_exporter import JsonExporter
from scayid.export.qr_exporter import QrExporter
from scayid.export.txt_exporter import TxtExporter
from scayid.export.vcard_exporter import VcardExporter
from scayid.services.identity_service import ExportConfig, IdentityService


def test_identity_service_export_creates_files(tmp_path: Path) -> None:
    service = IdentityService()
    config = ExportConfig(
        formats=["txt", "json", "csv", "html", "vcf", "qr"],
        output_dir=tmp_path,
        include_avatar=False,
        offline=True,
    )
    result = service.generate_and_export(seed=42, config=config)
    assert result.output_dir.exists()
    assert any(path.suffix == ".html" for path in result.files)
    assert any(path.suffix == ".json" for path in result.files)
    assert any(path.suffix == ".vcf" for path in result.files)
    assert any(path.name.endswith("_qr.png") for path in result.files)


def test_individual_exporters(tmp_path: Path) -> None:
    identity = FakerProvider().generate(seed=5)
    stem = "test_identity"

    json_path = JsonExporter().export(identity, tmp_path, stem)[0]
    assert json.loads(json_path.read_text(encoding="utf-8"))["personal"]["name"] == identity.name

    csv_path = CsvExporter().export(identity, tmp_path, stem)[0]
    assert csv_path.exists()

    txt_path = TxtExporter().export(identity, tmp_path, stem)[0]
    assert identity.name in txt_path.read_text(encoding="utf-8")

    html_path = HtmlExporter(theme="minimal").export(identity, tmp_path, stem)[0]
    assert "<html" in html_path.read_text(encoding="utf-8").lower()

    vcard_paths, vcard = VcardExporter().export(identity, tmp_path, stem)
    assert "BEGIN:VCARD" in vcard
    qr_path = QrExporter().export_vcard(vcard, tmp_path, stem)[0]
    assert qr_path.exists()


def test_batch_generate(tmp_path: Path) -> None:
    service = IdentityService()
    config = ExportConfig(formats=["json"], output_dir=tmp_path, offline=True)
    results = service.batch_generate(3, base_seed=100, config=config)
    assert len(results) == 3
    names = {result.identity.name for result in results}
    assert len(names) == 3
