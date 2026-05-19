"""Resolver for instantearn.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class InstantearnInResolver(AbstractShortenerResolver):
    """Resolver for instantearn.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["instantearn.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve instantearn.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://get.instantearn.in/",
            referer="https://love.petrainer.in/",
            wait_time=5
        )
        return LinkResult(url=bypassed_url)
