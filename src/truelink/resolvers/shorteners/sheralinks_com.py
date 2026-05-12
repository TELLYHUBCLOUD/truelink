"""Resolver for sheralinks.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class SheralinksComResolver(AbstractShortenerResolver):
    """Resolver for sheralinks.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["sheralinks.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve sheralinks.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://sheralinks.com/",
            referer="https://blogyindia.com/",
            wait_time=0.8
        )
        return LinkResult(url=bypassed_url)
