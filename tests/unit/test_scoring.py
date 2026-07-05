"""Unit tests for scoring engine."""

from scayid.core.intelligence.scoring import ScoringEngine
from scayid.core.providers.faker_provider import FakerProvider


def test_score_returns_valid_ranges() -> None:
    identity = FakerProvider().generate(seed=42)
    score = ScoringEngine().score(identity)
    assert 0 <= score.completeness <= 100
    assert 0 <= score.coherence <= 100
    assert 0 <= score.realism <= 100
    assert score.threat_level in {"LOW", "MEDIUM", "HIGH"}
