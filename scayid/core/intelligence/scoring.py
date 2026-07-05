"""Identity quality scoring."""

from __future__ import annotations

from scayid.core.intelligence.coherence import CoherenceEngine
from scayid.core.models.identity import Identity, IdentityScore


class ScoringEngine:
    """Compute completeness, coherence, realism, and threat level."""

    REQUIRED_FIELDS = [
        "name",
        "gender",
        "birthday",
        "email",
        "telephone",
        "street",
        "country",
        "occupation",
        "credit_card_number",
        "social_security",
    ]

    def __init__(self) -> None:
        self._coherence = CoherenceEngine()

    def score(self, identity: Identity) -> IdentityScore:
        flat = identity.to_flat_dict()
        filled = sum(1 for key in self.REQUIRED_FIELDS if flat.get(key))
        completeness = int((filled / len(self.REQUIRED_FIELDS)) * 100)
        coherence = self._coherence.coherence_score(identity)
        realism = min(100, completeness - 5 + coherence // 2)

        if realism >= 85:
            threat = "HIGH"
        elif realism >= 65:
            threat = "MEDIUM"
        else:
            threat = "LOW"

        return IdentityScore(
            completeness=completeness,
            coherence=coherence,
            realism=realism,
            threat_level=threat,
        )
