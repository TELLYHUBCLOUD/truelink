"""Resolver for dalink.in URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class DalinkInResolver(AbstractShortenerResolver):
    """Resolver for dalink.in URLs."""

    DOMAINS: ClassVar[list[str]] = ["dalink.in"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve dalink.in URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://get.tamilhit.tech/MR-X/tamil/",
            referer="https://www.tamilhit.tech/",
            wait_time=8
        )
        return LinkResult(url=bypassed_url)
