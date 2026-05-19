"""Resolver for link1s.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Link1sComResolver(AbstractShortenerResolver):
    """Resolver for link1s.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["link1s.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve link1s.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://link1s.com",
            referer="https://anhdep24.com/",
            wait_time=9
        )
        return LinkResult(url=bypassed_url)
