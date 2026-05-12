"""Resolver for tinyfy.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class TinyfyInResolver(AbstractShortenerResolver):
    """Resolver for tinyfy.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["tinyfy.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve tinyfy.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://tinyfy.in",
            referer="https://www.yotrickslog.tech/",
            wait_time=0
        )
        return LinkResult(url=bypassed_url)
