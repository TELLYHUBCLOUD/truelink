"""Resolver for earn4link.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Earn4linkInResolver(AbstractShortenerResolver):
    """Resolver for earn4link.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["earn4link.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve earn4link.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://m.open2get.in/",
            referer="https://ezeviral.com/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
