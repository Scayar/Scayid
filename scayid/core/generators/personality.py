"""Personality and preference generation."""

from __future__ import annotations

import random

from scayid.core.models.identity import Preferences


class PersonalityGenerator:
    """Generate personality-linked preferences."""

    DEFAULT_INTERESTS = [
        "Ethical hacking",
        "Cybersecurity",
        "Open source coding",
        "Digital art",
        "Cryptocurrency",
        "AI & machine learning",
        "Privacy advocacy",
        "Photography",
        "Travel",
        "Fitness",
    ]

    def generate(self, rng: random.Random, interests: list[str] | None = None) -> Preferences:
        pool = interests or self.DEFAULT_INTERESTS
        return Preferences(
            interest=rng.choice(pool),
            favorite_color=rng.choice(["Blue", "Green", "Black", "Red", "Purple", "Cyan"]),
            favorite_movie=rng.choice(
                ["The Matrix", "Inception", "Interstellar", "Blade Runner 2049", "Mr. Robot"]
            ),
            favorite_music=rng.choice(["Electronic", "Rock", "Jazz", "Hip Hop", "Classical"]),
            favorite_song=rng.choice(["Bohemian Rhapsody", "Stairway to Heaven", "Imagine"]),
            favorite_book=rng.choice(
                ["1984", "Neuromancer", "The Art of War", "Clean Code", "Sandworm"]
            ),
            favorite_sports=rng.choice(["Soccer", "Basketball", "Tennis", "Running", "Swimming"]),
            favorite_tv=rng.choice(["Mr. Robot", "Black Mirror", "Breaking Bad", "Silicon Valley"]),
            favorite_movie_star=rng.choice(
                ["Keanu Reeves", "Scarlett Johansson", "Leonardo DiCaprio"]
            ),
            favorite_singer=rng.choice(["Daft Punk", "Adele", "The Weeknd"]),
            favorite_food=rng.choice(["Pizza", "Sushi", "Burgers", "Pasta", "Tacos"]),
        )
