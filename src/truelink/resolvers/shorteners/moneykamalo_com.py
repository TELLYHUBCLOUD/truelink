"""Resolver for moneykamalo.com URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class MoneykamaloComResolver(AbstractShortenerResolver):
    """Resolver for moneykamalo.com URLs."""

    DOMAINS: ClassVar[list[str]] = ["moneykamalo.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve moneykamalo.com URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://go.moneykamalo.com/",
            referer="https://bloging.techkeshri.com/",
            wait_time=4
        )
        return LinkResult(url=bypassed_url)
