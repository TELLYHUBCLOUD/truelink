"""Resolver for urllinkshort.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class UrllinkshortInResolver(AbstractShortenerResolver):
    """Resolver for urllinkshort.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["urllinkshort.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve urllinkshort.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://web.urllinkshort.in",
            referer="https://suntechu.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
