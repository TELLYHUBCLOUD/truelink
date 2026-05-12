"""Resolver for bindaaslinks.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class BindaaslinksComResolver(AbstractShortenerResolver):
    """Resolver for bindaaslinks.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["bindaaslinks.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve bindaaslinks.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://appsinsta.com/blog",
            referer="https://pracagov.com/",
            wait_time=3
        )
        return LinkResult(url=bypassed_url)
