"""Resolver for kpslink.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class KpslinkInResolver(AbstractShortenerResolver):
    """Resolver for kpslink.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["kpslink.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve kpslink.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://kpslink.in/",
            referer="https://infotamizhan.xyz/",
            wait_time=3.1
        )
        return LinkResult(url=bypassed_url)
