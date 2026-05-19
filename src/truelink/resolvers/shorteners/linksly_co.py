"""Resolver for linksly.co URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LinkslyCoResolver(AbstractShortenerResolver):
    """Resolver for linksly.co URLs."""

    DOMAINS: ClassVar[list[str]] = ["linksly.co"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve linksly.co URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.linksly.co/",
            referer="https://en.themezon.net/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
