"""Resolver for tglink.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class TglinkInResolver(AbstractShortenerResolver):
    """Resolver for tglink.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["tglink.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve tglink.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://tglink.in/",
            referer="https://www.proappapk.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
