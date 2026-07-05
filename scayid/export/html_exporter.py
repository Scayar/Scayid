"""HTML profile exporter using Jinja2 templates."""

from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from scayid.core.models.identity import Identity
from scayid.export.base import Exporter
from scayid.utils.paths import template_dir


class HtmlExporter(Exporter):
    THEMES = {"hacker", "minimal", "corporate"}

    def __init__(self, theme: str = "hacker") -> None:
        self.theme = theme if theme in self.THEMES else "hacker"
        self._env = Environment(
            loader=FileSystemLoader(str(template_dir())),
            autoescape=select_autoescape(["html", "xml"]),
        )

    def export(
        self,
        identity: Identity,
        output_dir: Path,
        stem: str,
        profile_pic: str | None = None,
    ) -> list[Path]:
        template_name = f"profile_{self.theme}.html.j2"
        try:
            template = self._env.get_template(template_name)
        except Exception:
            template = self._env.get_template("profile_hacker.html.j2")

        data = identity.to_flat_dict()
        sections = identity.sections_for_display()
        path = output_dir / f"{stem}.html"
        html = template.render(
            identity=identity,
            data=data,
            sections=sections,
            stem=stem,
            profile_pic=profile_pic,
            score=identity.score,
        )
        path.write_text(html, encoding="utf-8")
        return [path]
