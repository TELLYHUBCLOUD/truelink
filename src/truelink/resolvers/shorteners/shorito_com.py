"""Resolver for shorito.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class ShoritoComResolver(AbstractShortenerResolver):
    """Resolver for shorito.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["shorito.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve shorito.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.shorito.com/",
            referer="https://healthgo.gorating.in/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
