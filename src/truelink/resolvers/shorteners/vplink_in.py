"""Resolver for vplink.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class VplinkInResolver(AbstractShortenerResolver):
    """Resolver for vplink.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["vplink.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve vplink.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://vplink.in",
            referer="https://insurance.findgptprompts.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
