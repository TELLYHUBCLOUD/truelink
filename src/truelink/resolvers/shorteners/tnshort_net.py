"""Resolver for tnshort.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class TnshortNetResolver(AbstractShortenerResolver):
    """Resolver for tnshort.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["tnshort.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve tnshort.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://news.sagenews.in/",
            referer="https://movies.djnonstopmusic.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
