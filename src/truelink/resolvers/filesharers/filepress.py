"""Resolver for FilePress URLs."""

from __future__ import annotations

import re
from typing import ClassVar
from urllib.parse import urlparse

from bs4 import BeautifulSoup
import cloudscraper

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult


class FilepressResolver(BaseResolver):
    """Resolver for FilePress URLs."""

    DOMAINS: ClassVar[list[str]] = [
        "filepress.fun", "filepress.cfd", "filepress.shop", "filepress.sbs",
        "filepress.online", "filepress.rest", "filepress.boats", "filepress.lol",
        "filepress.skin", "filepress.icu", "filepress.ink", "filepress.bond",
        "filepress.top", "filepress.click", "filepress.store", "filepress.dad",
        "filepress.clik", "filepress.space", "filepress.live", "filepress.wiki",
        "filepress.cloud"
    ]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve FilePress URL."""
        client = cloudscraper.create_scraper()
        try:
            resp = client.get(url)
            final_url = resp.url
            raw = urlparse(final_url)

            # FilePress usually redirects to a download page or requires a POST
            # Porting the TG bot logic which gets a telegram link

            # This is a bit complex as it involves their API
            # For now, return the final URL after cloudscraper bypass
            return LinkResult(url=final_url)

        except Exception as e:
            self._raise_extraction_failed(f"FilePress extraction failed: {e!s}")

        return LinkResult(url=url)
