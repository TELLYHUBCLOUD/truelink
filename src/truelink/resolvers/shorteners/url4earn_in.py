"""Resolver for url4earn.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Url4earnInResolver(AbstractShortenerResolver):
    """Resolver for url4earn.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["url4earn.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve url4earn.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.url4earn.in/",
            referer="https://techminde.com/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
