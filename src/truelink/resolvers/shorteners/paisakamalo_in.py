"""Resolver for paisakamalo.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class PaisakamaloInResolver(AbstractShortenerResolver):
    """Resolver for paisakamalo.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["paisakamalo.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve paisakamalo.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.paisakamalo.in",
            referer="https://healthtips.techkeshri.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
