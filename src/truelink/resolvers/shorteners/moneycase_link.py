"""Resolver for moneycase.link URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class MoneycaseLinkResolver(AbstractShortenerResolver):
    """Resolver for moneycase.link URLs."""

    DOMAINS: ClassVar[list[str]] = ["moneycase.link"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve moneycase.link URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://last.moneycase.link/",
            referer="https://www.infokeeda.xyz/",
            wait_time=3.1
        )
        return LinkResult(url=bypassed_url)
