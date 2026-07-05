"""Gender validation helpers."""

from __future__ import annotations


def normalize_gender(gender: str | None) -> str | None:
    if not gender:
        return None
    value = gender.strip().lower()
    if value in {"male", "m"}:
        return "male"
    if value in {"female", "f"}:
        return "female"
    return value


def validate_gender_match(detected: str, target: str | None) -> bool:
    if not target:
        return True
    if detected == "unknown":
        return True
    return target.lower() in detected.lower()
