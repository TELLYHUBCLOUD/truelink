"""Resolver for pdiskshortener.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class PdiskshortenerComResolver(AbstractShortenerResolver):
    """Resolver for pdiskshortener.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["pdiskshortener.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve pdiskshortener.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://pdiskshortener.com/",
            referer="",
            wait_time=10
        )
        return LinkResult(url=bypassed_url)
