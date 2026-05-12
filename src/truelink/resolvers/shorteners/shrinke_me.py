"""Resolver for shrinke.me URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class ShrinkeMeResolver(AbstractShortenerResolver):
    """Resolver for shrinke.me URLs."""

    DOMAINS: ClassVar[list[str]] = ["shrinke.me"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve shrinke.me URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://en.shrinke.me/",
            referer="https://themezon.net/",
            wait_time=15
        )
        return LinkResult(url=bypassed_url)
