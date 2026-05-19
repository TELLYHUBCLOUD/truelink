"""Resolver for modijiurl.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class ModijiurlComResolver(AbstractShortenerResolver):
    """Resolver for modijiurl.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["modijiurl.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve modijiurl.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://modijiurl.com/",
            referer="https://loanoffering.in/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
