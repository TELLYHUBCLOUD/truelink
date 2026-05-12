"""Resolver for lolshort.tech URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LolshortTechResolver(AbstractShortenerResolver):
    """Resolver for lolshort.tech URLs."""

    DOMAINS: ClassVar[list[str]] = ["lolshort.tech"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve lolshort.tech URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://get.lolshort.tech/",
            referer="https://tech.animezia.com/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
