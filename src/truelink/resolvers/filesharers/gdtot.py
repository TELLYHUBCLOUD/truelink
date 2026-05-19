"""Resolver for GDToT URLs."""

from __future__ import annotations

import re
from base64 import b64decode
from typing import ClassVar
from urllib.parse import urlparse

from bs4 import BeautifulSoup
import cloudscraper

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult


class GdtotResolver(BaseResolver):
    """Resolver for GDToT URLs."""

    DOMAINS: ClassVar[list[str]] = ["gdtot.com", "gdtot.pro", "gdtot.org", "gdtot.li", "gdtot.in", "gdtot.li"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve GDToT URL."""
        # Use cloudscraper for GDToT
        client = cloudscraper.create_scraper()
        try:
            resp = client.get(url)
            final_url = resp.url
            p_url = urlparse(final_url)

            # Try DDL first
            res = client.post(
                f"{p_url.scheme}://{p_url.hostname}/ddl",
                data={"dl": str(final_url.split("/")[-1])},
            )

            drive_link = re.findall(r"myDl\('(.*?)'\)", res.text)
            if drive_link and "drive.google.com" in drive_link[0]:
                d_link = drive_link[0]
                return LinkResult(url=d_link)

            # Logic for GDTOT_CRYPT could be added here if we had a way to pass config
            self._raise_extraction_failed("Drive link not found. GDTOT_CRYPT might be required.")

        except Exception as e:
            self._raise_extraction_failed(f"GDToT extraction failed: {e!s}")

        return LinkResult(url=url)
