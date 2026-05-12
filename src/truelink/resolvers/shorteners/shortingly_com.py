"""Resolver for shortingly.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class ShortinglyComResolver(AbstractShortenerResolver):
    """Resolver for shortingly.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["shortingly.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve shortingly.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.blogytube.com/",
            referer="https://blogytube.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
