"""Resolver for bringlifes.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class BringlifesComResolver(AbstractShortenerResolver):
    """Resolver for bringlifes.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["bringlifes.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve bringlifes.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://bringlifes.com/",
            referer="https://loanoffering.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
