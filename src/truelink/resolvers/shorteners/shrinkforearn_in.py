"""Resolver for shrinkforearn.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class ShrinkforearnInResolver(AbstractShortenerResolver):
    """Resolver for shrinkforearn.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["shrinkforearn.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve shrinkforearn.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://shrinkforearn.in/",
            referer="https://wp.uploadfiles.in/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
