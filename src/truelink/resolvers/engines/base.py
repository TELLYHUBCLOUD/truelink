from __future__ import annotations

import asyncio
from typing import TYPE_CHECKING

from cloudscraper import create_scraper

if TYPE_CHECKING:
    import aiohttp


class BaseEngine:
    """Base class for bypass engines."""

    def __init__(self, session: aiohttp.ClientSession) -> None:
        self.session = session
        self.scraper = create_scraper(allow_brotli=False)

    async def get(self, url: str, **kwargs) -> aiohttp.ClientResponse:
        return await self.session.get(url, **kwargs)

    async def post(self, url: str, **kwargs) -> aiohttp.ClientResponse:
        return await self.session.post(url, **kwargs)

    async def scraper_get(self, url: str, **kwargs):
        return await asyncio.to_thread(self.scraper.get, url, **kwargs)

    async def scraper_post(self, url: str, **kwargs):
        return await asyncio.to_thread(self.scraper.post, url, **kwargs)
