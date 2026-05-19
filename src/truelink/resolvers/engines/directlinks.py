from __future__ import annotations

import re
import asyncio
from typing import TYPE_CHECKING
from bs4 import BeautifulSoup
from cloudscraper import create_scraper

from truelink.exceptions import ExtractionFailedException

if TYPE_CHECKING:
    import aiohttp


async def mediafire_bypass(session: aiohttp.ClientSession, url: str) -> str:
    """Bypass MediaFire."""
    async with session.get(url) as resp:
        html = await resp.text()
    
    # MediaFire direct link is usually in the 'aria-label="Download file"' button or in a script
    match = re.search(r'href="(https?://download\d+\.mediafire\.com/[^"]+)"', html)
    if match:
        return match.group(1)
        
    raise ExtractionFailedException("MediaFire direct link not found")


async def yandex_disk_bypass(session: aiohttp.ClientSession, url: str) -> str:
    """Bypass Yandex Disk."""
    # Yandex Disk links can be resolved via their public API
    api_url = f"https://cloud-api.yandex.net/v1/disk/public/resources/download?public_key={url}"
    async with session.get(api_url) as resp:
        data = await resp.json()
        if "href" in data:
            return data["href"]
            
    raise ExtractionFailedException("Yandex Disk download link not found")
