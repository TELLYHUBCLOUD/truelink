"""Resolver for indyshare.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class IndyshareNetResolver(AbstractShortenerResolver):
    """Resolver for indyshare.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["indyshare.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve indyshare.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://indyshare.net",
            referer="https://insurancewolrd.in/",
            wait_time=3.1
        )
        return LinkResult(url=bypassed_url)
