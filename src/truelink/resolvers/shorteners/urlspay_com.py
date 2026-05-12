"""Resolver for urlspay.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class UrlspayComResolver(AbstractShortenerResolver):
    """Resolver for urlspay.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["urlspay.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve urlspay.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://finance.smallinfo.in/",
            referer="https://tech.filmypoints.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
