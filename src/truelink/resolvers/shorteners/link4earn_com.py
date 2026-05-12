"""Resolver for link4earn.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Link4earnComResolver(AbstractShortenerResolver):
    """Resolver for link4earn.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["link4earn.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve link4earn.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://link4earn.com",
            referer="https://studyis.xyz/",
            wait_time=6
        )
        return LinkResult(url=bypassed_url)
