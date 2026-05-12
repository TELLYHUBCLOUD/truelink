"""Resolver for linkjust.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LinkjustComResolver(AbstractShortenerResolver):
    """Resolver for linkjust.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["linkjust.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve linkjust.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://linkjust.com/",
            referer="https://forexrw7.com/",
            wait_time=3.1
        )
        return LinkResult(url=bypassed_url)
