"""Resolver for ez4short.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Ez4shortComResolver(AbstractShortenerResolver):
    """Resolver for ez4short.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["ez4short.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve ez4short.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://ez4short.com/",
            referer="https://ez4mods.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
