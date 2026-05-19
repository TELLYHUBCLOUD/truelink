"""Resolver for rocklinks.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class RocklinksNetResolver(AbstractShortenerResolver):
    """Resolver for rocklinks.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["rocklinks.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve rocklinks.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://land.povathemes.com/",
            referer="https://blog.disheye.com/",
            wait_time=4.9
        )
        return LinkResult(url=bypassed_url)
