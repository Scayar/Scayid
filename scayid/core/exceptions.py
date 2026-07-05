"""Shared exception types for Scayid."""

from __future__ import annotations


class ScayidError(Exception):
    """Base exception for all Scayid errors."""


class ProviderError(ScayidError):
    """Raised when a data provider fails."""


class ValidationError(ScayidError):
    """Raised when identity validation fails."""


class ExportError(ScayidError):
    """Raised when export operations fail."""


class ConfigurationError(ScayidError):
    """Raised when configuration is invalid."""
