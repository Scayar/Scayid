"""Path helpers for safe output management."""

from __future__ import annotations

import re
from pathlib import Path


def sanitize_name(name: str) -> str:
    """Convert an identity name into a safe directory/file stem."""
    cleaned = re.sub(r"[^\w\s-]", "", name, flags=re.UNICODE)
    cleaned = re.sub(r"\s+", "_", cleaned.strip())
    return cleaned or "identity"


def ensure_output_dir(base_dir: Path, identity_name: str) -> Path:
    """Create and return a dedicated output directory without changing cwd."""
    target = base_dir / sanitize_name(identity_name)
    target.mkdir(parents=True, exist_ok=True)
    return target


def template_dir() -> Path:
    """Return the templates directory bundled with the project."""
    candidates = [
        Path(__file__).resolve().parents[2] / "templates",
        Path(__file__).resolve().parents[1] / "templates",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return candidates[0]
