"""Resolver for onepagelink.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class OnepagelinkInResolver(AbstractShortenerResolver):
    """Resolver for onepagelink.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["onepagelink.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve onepagelink.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.onepagelink.in/",
            referer="https://gorating.in/",
            wait_time=3.1
        )
        return LinkResult(url=bypassed_url)
