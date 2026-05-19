"""Resolver for earn2me.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class Earn2meComResolver(AbstractShortenerResolver):
    """Resolver for earn2me.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["earn2me.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve earn2me.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://blog.filepresident.com/",
            referer="https://easyworldbusiness.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
