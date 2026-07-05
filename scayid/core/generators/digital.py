"""Digital footprint generation."""

from __future__ import annotations

import random
import uuid

from scayid.core.models.identity import DigitalFootprint, OnlinePresence


class DigitalGenerator:
    """Generate digital footprint metadata."""

    def generate(self, rng: random.Random) -> tuple[DigitalFootprint, OnlinePresence]:
        system = rng.choice(["Windows 11 Pro", "macOS Sonoma", "Ubuntu 22.04 LTS"])
        if "Windows" in system:
            user_agent = (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
            )
        elif "macOS" in system:
            user_agent = (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_3) AppleWebKit/605.1.15 "
                "(KHTML, like Gecko) Version/17.2 Safari/605.1.15"
            )
        else:
            user_agent = (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
            )

        digital = DigitalFootprint(
            browser_user_agent=user_agent,
            system=system,
            guid=str(uuid.UUID(int=rng.getrandbits(128))),
            register_time=rng.choice(["2020", "2021", "2022", "2023", "2024"]),
            register_ip=(
                f"{rng.randint(1, 223)}.{rng.randint(0, 255)}."
                f"{rng.randint(0, 255)}.{rng.randint(1, 254)}"
            ),
            ups_tracking="1Z" + "".join(rng.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=16)),
        )

        online = OnlinePresence(
            online_status=rng.choice(["Online", "Away", "Busy"]),
            online_signature=rng.choice(
                [
                    "Stay curious.",
                    "Code. Break. Fix. Repeat.",
                    "Privacy is a right.",
                    "Learning every day.",
                ]
            ),
            online_biography="Digital enthusiast exploring technology and security.",
            points=str(rng.randint(100, 9999)),
            level=str(rng.randint(1, 50)),
            number_of_comments=str(rng.randint(0, 500)),
            posted_articles=str(rng.randint(0, 100)),
            friends=str(rng.randint(10, 999)),
            verified_status=rng.choice(["Verified", "Unverified"]),
        )
        return digital, online
