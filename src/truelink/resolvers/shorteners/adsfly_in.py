"""Resolver for adsfly.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class AdsflyInResolver(AbstractShortenerResolver):
    """Resolver for adsfly.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["adsfly.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve adsfly.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.adsfly.in/",
            referer="https://letest25.co/",
            wait_time=3
        )
        return LinkResult(url=bypassed_url)
