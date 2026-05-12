"""Resolver for v2links.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class V2linksComResolver(AbstractShortenerResolver):
    """Resolver for v2links.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["v2links.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve v2links.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://vzu.us/",
            referer="https://newsbawa.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
