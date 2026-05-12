"""Resolver for publicearn.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class PublicearnComResolver(AbstractShortenerResolver):
    """Resolver for publicearn.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["publicearn.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve publicearn.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://publicearn.com/",
            referer="https://careersides.com/",
            wait_time=4.9
        )
        return LinkResult(url=bypassed_url)
