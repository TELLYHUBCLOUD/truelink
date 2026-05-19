"""Resolver for short2url.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Short2urlInResolver(AbstractShortenerResolver):
    """Resolver for short2url.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["short2url.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve short2url.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://techyuth.xyz/blog",
            referer="https://blog.coin2pay.xyz/",
            wait_time=10
        )
        return LinkResult(url=bypassed_url)
