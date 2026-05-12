"""Resolver for evolinks.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class EvolinksInResolver(AbstractShortenerResolver):
    """Resolver for evolinks.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["evolinks.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve evolinks.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://ads.evolinks.in/",
            referer="",
            wait_time=3
        )
        return LinkResult(url=bypassed_url)
