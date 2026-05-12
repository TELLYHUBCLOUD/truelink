"""Resolver for linkyearn.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LinkyearnComResolver(AbstractShortenerResolver):
    """Resolver for linkyearn.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["linkyearn.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve linkyearn.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://linkyearn.com",
            referer="https://gktech.uk/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
