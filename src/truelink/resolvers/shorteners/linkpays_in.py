"""Resolver for linkpays.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class LinkpaysInResolver(AbstractShortenerResolver):
    """Resolver for linkpays.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["linkpays.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve linkpays.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://tech.smallinfo.in/Gadget/",
            referer="https://finance.filmypoints.in/",
            wait_time=6
        )
        return LinkResult(url=bypassed_url)
