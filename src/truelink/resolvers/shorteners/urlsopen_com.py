"""Resolver for urlsopen.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class UrlsopenComResolver(AbstractShortenerResolver):
    """Resolver for urlsopen.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["urlsopen.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve urlsopen.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://s.humanssurvival.com/",
            referer="https://1topjob.xyz/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
