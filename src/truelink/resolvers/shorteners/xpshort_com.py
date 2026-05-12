"""Resolver for xpshort.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class XpshortComResolver(AbstractShortenerResolver):
    """Resolver for xpshort.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["xpshort.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve xpshort.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://xpshort.com/",
            referer="https://www.comptegratuite.com/",
            wait_time=4.9
        )
        return LinkResult(url=bypassed_url)
