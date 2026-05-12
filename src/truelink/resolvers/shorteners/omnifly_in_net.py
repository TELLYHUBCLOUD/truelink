"""Resolver for omnifly.in.net URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class OmniflyInNetResolver(AbstractShortenerResolver):
    """Resolver for omnifly.in.net URLs."""

    DOMAINS: ClassVar[list[str]] = ["omnifly.in.net"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve omnifly.in.net URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://f.omnifly.in.net/",
            referer="https://ignitesmm.com/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
