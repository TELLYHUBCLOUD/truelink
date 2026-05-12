"""Resolver for krownlinks.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class KrownlinksComResolver(AbstractShortenerResolver):
    """Resolver for krownlinks.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["krownlinks.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve krownlinks.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.hostadviser.net/",
            referer="blog.hostadviser.net/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
