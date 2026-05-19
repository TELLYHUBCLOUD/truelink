"""Resolver for tamizhmasters.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class TamizhmastersComResolver(AbstractShortenerResolver):
    """Resolver for tamizhmasters.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["tamizhmasters.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve tamizhmasters.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://tamizhmasters.com/",
            referer="https://pokgames.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
