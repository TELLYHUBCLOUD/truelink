"""Resolver for mplaylink.in.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class MplaylinkInNetResolver(AbstractShortenerResolver):
    """Resolver for mplaylink.in.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["mplaylink.in.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve mplaylink.in.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://tera-box.cloud/",
            referer="https://mvplaylink.in.net/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
