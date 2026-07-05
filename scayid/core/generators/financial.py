"""Financial and security field generation."""

from __future__ import annotations

import random
import string

from scayid.core.models.identity import FinancialInfo, SecurityInfo
from scayid.utils.luhn import generate_luhn_valid


class FinancialGenerator:
    """Generate coherent financial credentials."""

    CARD_TYPES = {
        "Visa": ("4", 16),
        "MasterCard": ("5", 16),
        "Amex": ("34", 15),
        "Discover": ("6", 16),
    }

    def generate(self, email: str, rng: random.Random) -> tuple[FinancialInfo, SecurityInfo]:
        card_type, (prefix, length) = rng.choice(list(self.CARD_TYPES.items()))
        card_number = generate_luhn_valid(prefix, length)
        grouped = " ".join(card_number[i : i + 4] for i in range(0, len(card_number), 4))
        cvv_length = 4 if card_type == "Amex" else 3

        financial = FinancialInfo(
            credit_card_type=card_type,
            credit_card_number=grouped,
            cvv2="".join(rng.choices(string.digits, k=cvv_length)),
            expires=f"{rng.randint(1, 12):02d}/{rng.randint(26, 30)}",
            paypal=email,
            western_union_mtcn="".join(rng.choices(string.digits, k=10)),
            moneygram_mtcn="".join(rng.choices(string.digits, k=10)),
            account_balance=f"${rng.randint(500, 25000):,}.00",
            preferred_payment=rng.choice(["PayPal", "Credit Card", "Wire Transfer"]),
        )

        security = SecurityInfo(
            social_security=(
                f"{rng.randint(100, 999)}-{rng.randint(10, 99)}-{rng.randint(1000, 9999)}"
            ),
            passport=rng.choice(["X", "Y", "Z"]) + "".join(rng.choices(string.digits, k=7)),
            driver_license=(
                rng.choice(string.ascii_uppercase)
                + "".join(rng.choices(string.digits, k=3))
                + "-"
                + "".join(rng.choices(string.digits, k=4))
                + "-"
                + "".join(rng.choices(string.digits, k=4))
            ),
            car_license_plate=(
                "".join(rng.choices(string.ascii_uppercase, k=3))
                + "-"
                + "".join(rng.choices(string.digits, k=4))
            ),
            vehicle=rng.choice(
                ["Toyota Camry", "Honda Civic", "Tesla Model 3", "Ford F-150", "BMW 3 Series"]
            ),
            security_question=rng.choice(
                [
                    "What was your first pet's name?",
                    "What city were you born in?",
                    "What is your mother's maiden name?",
                ]
            ),
            security_answer=rng.choice(["Shadow", "Springfield", "Johnson", "Luna"]),
        )
        return financial, security
