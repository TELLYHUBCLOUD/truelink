"""Resolver for dtglinks.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class DtglinksInResolver(AbstractShortenerResolver):
    """Resolver for dtglinks.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["dtglinks.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve dtglinks.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://happyfiles.dtglinks.in/",
            referer="https://tech.filohappy.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
