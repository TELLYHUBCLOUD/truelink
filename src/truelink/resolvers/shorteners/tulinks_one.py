"""Resolver for tulinks.one URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class TulinksOneResolver(AbstractShortenerResolver):
    """Resolver for tulinks.one URLs."""

    DOMAINS: ClassVar[list[str]] = ["tulinks.one"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve tulinks.one URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://tulinks.one",
            referer="https://www.blogger.com/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
