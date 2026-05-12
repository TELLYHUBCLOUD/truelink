"""Resolver for droplink.co URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class DroplinkCoResolver(AbstractShortenerResolver):
    """Resolver for droplink.co URLs."""

    DOMAINS: ClassVar[list[str]] = ["droplink.co"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve droplink.co URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://droplink.co/",
            referer="https://yoshare.net/",
            wait_time=3.1
        )
        return LinkResult(url=bypassed_url)
