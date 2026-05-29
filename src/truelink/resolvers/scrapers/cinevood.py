"""Resolver for cinevood."""
from __future__ import annotations

from typing import ClassVar

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.scrapers import cinevood_scrape
from truelink.types import LinkResult


class CinevoodResolver(BaseResolver):
    """Resolver for CinevoodResolver."""

    DOMAINS: ClassVar[list[str]] = ["cinevood.legal", "cinevood.onl", "cinevood.com"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve the URL."""
        bypassed_url = await cinevood_scrape(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
