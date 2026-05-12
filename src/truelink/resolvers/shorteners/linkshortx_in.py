"""Resolver for linkshortx.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LinkshortxInResolver(AbstractShortenerResolver):
    """Resolver for linkshortx.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["linkshortx.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve linkshortx.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://linkshortx.in/",
            referer="https://nanotech.org.in/",
            wait_time=4.9
        )
        return LinkResult(url=bypassed_url)
