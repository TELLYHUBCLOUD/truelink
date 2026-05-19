"""Resolver for linkfly.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LinkflyNetResolver(AbstractShortenerResolver):
    """Resolver for linkfly.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["linkfly.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve linkfly.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://insurance.yosite.net/",
            referer="https://yosite.net/",
            wait_time=10
        )
        return LinkResult(url=bypassed_url)
