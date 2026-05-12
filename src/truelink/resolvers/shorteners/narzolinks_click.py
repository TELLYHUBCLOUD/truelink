"""Resolver for narzolinks.click URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class NarzolinksClickResolver(AbstractShortenerResolver):
    """Resolver for narzolinks.click URLs."""

    DOMAINS: ClassVar[list[str]] = ["narzolinks.click"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve narzolinks.click URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.narzolinks.click/",
            referer="https://hydtech.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
