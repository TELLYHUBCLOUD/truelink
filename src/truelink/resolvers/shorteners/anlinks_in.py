"""Resolver for anlinks.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class AnlinksInResolver(AbstractShortenerResolver):
    """Resolver for anlinks.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["anlinks.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve anlinks.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://anlinks.in/",
            referer="https://dsblogs.fun/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
