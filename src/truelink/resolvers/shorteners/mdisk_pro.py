"""Resolver for mdisk.pro URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class MdiskProResolver(AbstractShortenerResolver):
    """Resolver for mdisk.pro URLs."""

    DOMAINS: ClassVar[list[str]] = ["mdisk.pro"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve mdisk.pro URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://mdisk.pro",
            referer="https://www.meclipstudy.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
