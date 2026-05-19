"""Resolver for ronylink.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class RonylinkComResolver(AbstractShortenerResolver):
    """Resolver for ronylink.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["ronylink.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve ronylink.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.ronylink.com/",
            referer="https://livejankari.com/",
            wait_time=3
        )
        return LinkResult(url=bypassed_url)
