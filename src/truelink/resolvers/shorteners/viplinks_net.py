"""Resolver for viplinks.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class ViplinksNetResolver(AbstractShortenerResolver):
    """Resolver for viplinks.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["viplinks.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve viplinks.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://m.vip-link.net/",
            referer="https://m.leadcricket.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
