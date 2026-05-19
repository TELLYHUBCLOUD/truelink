"""Resolver for ziplinker.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class ZiplinkerNetResolver(AbstractShortenerResolver):
    """Resolver for ziplinker.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["ziplinker.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve ziplinker.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://ziplinker.net",
            referer="https://fintech.techweeky.com/",
            wait_time=1
        )
        return LinkResult(url=bypassed_url)
