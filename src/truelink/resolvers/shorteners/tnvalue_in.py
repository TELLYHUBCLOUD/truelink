"""Resolver for tnvalue.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class TnvalueInResolver(AbstractShortenerResolver):
    """Resolver for tnvalue.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["tnvalue.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve tnvalue.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://page.finclub.in/",
            referer="https://finclub.in/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
