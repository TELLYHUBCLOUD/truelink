"""Resolver for indianshortner.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class IndianshortnerComResolver(AbstractShortenerResolver):
    """Resolver for indianshortner.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["indianshortner.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve indianshortner.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://indianshortner.com/",
            referer="https://moddingzone.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
