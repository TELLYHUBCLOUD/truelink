"""Resolver for mdiskshortner.link URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.types import LinkResult
from .abstract_shortener import AbstractShortenerResolver

class MdiskshortnerLinkResolver(AbstractShortenerResolver):
    """Resolver for mdiskshortner.link URLs."""

    DOMAINS: ClassVar[list[str]] = ["mdiskshortner.link"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve mdiskshortner.link URL."""
        bypassed_url = await self.transcript_bypass(
            url,
            domain="https://mdiskshortner.link",
            referer="https://yosite.net/",
            wait_time=0
        )
        return LinkResult(url=bypassed_url)
