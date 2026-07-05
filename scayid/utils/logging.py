"""Logging configuration for Scayid."""

from __future__ import annotations

import logging


def setup_logging(verbose: bool = False) -> None:
    """Configure package logging."""
    level = logging.DEBUG if verbose else logging.WARNING
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    """Return a namespaced logger."""
    return logging.getLogger(f"scayid.{name}")
