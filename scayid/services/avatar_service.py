"""Avatar generation service."""

from __future__ import annotations

from pathlib import Path

import requests

from scayid.config.settings import settings
from scayid.core.models.identity import Identity
from scayid.utils.logging import get_logger

logger = get_logger("avatar")


class AvatarService:
    """Download profile pictures from DiceBear with graceful fallback."""

    def __init__(self, offline: bool = False) -> None:
        self.offline = offline
        self._cache: dict[str, bytes] = {}

    def generate(self, identity: Identity, output_dir: Path, stem: str) -> Path | None:
        if self.offline:
            return None

        seed = identity.name.replace(" ", "")[:20]
        cache_key = f"{seed}:{settings.avatar_size}"
        if cache_key in self._cache:
            content = self._cache[cache_key]
        else:
            url = (
                f"https://api.dicebear.com/7.x/adventurer/png"
                f"?seed={seed}&size={settings.avatar_size}&backgroundColor=b6e3f4,c0aede,d1d4f9"
            )
            try:
                response = requests.get(url, timeout=settings.request_timeout)
                if response.status_code != 200:
                    logger.warning("Avatar download failed with status %s", response.status_code)
                    return None
                content = response.content
                self._cache[cache_key] = content
            except requests.RequestException as exc:
                logger.warning("Avatar download failed: %s", exc)
                return None

        path = output_dir / f"{stem}_profile.png"
        path.write_bytes(content)
        return path
