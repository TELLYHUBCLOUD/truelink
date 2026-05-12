"""Resolver for sklinks.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class SklinksInResolver(AbstractShortenerResolver):
    """Resolver for sklinks.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["sklinks.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve sklinks.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://sklinks.in",
            referer="https://dailynew.online/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
