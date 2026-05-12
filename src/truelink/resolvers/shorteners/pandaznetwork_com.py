"""Resolver for pandaznetwork.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class PandaznetworkComResolver(AbstractShortenerResolver):
    """Resolver for pandaznetwork.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["pandaznetwork.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve pandaznetwork.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://pandaznetwork.com/",
            referer="https://panda.freemodsapp.xyz/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
