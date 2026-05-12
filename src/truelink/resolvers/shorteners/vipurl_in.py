"""Resolver for vipurl.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class VipurlInResolver(AbstractShortenerResolver):
    """Resolver for vipurl.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["vipurl.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve vipurl.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://count.vipurl.in/",
            referer="https://kiss6kartu.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
