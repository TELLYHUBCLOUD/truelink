"""Resolver for earn2short.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Earn2shortInResolver(AbstractShortenerResolver):
    """Resolver for earn2short.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["earn2short.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve earn2short.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.earn2short.in/",
            referer="https://tech.insuranceinfos.in/",
            wait_time=0.8
        )
        return LinkResult(url=bypassed_url)
