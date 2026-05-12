"""Resolver for sxslink.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class SxslinkComResolver(AbstractShortenerResolver):
    """Resolver for sxslink.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["sxslink.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve sxslink.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://getlink.sxslink.com/",
            referer="https://cinemapettai.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
