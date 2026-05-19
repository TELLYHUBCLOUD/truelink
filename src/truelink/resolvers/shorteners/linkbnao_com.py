"""Resolver for linkbnao.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LinkbnaoComResolver(AbstractShortenerResolver):
    """Resolver for linkbnao.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["linkbnao.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve linkbnao.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://vip.linkbnao.com",
            referer="https://ffworld.xyz/",
            wait_time=2
        )
        return LinkResult(url=bypassed_url)
