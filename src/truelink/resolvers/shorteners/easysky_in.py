"""Resolver for easysky.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class EasyskyInResolver(AbstractShortenerResolver):
    """Resolver for easysky.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["easysky.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve easysky.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://techy.veganab.co/",
            referer="https://camdigest.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
