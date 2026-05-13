from __future__ import annotations

import re
import asyncio
from typing import TYPE_CHECKING
from urllib.parse import urlparse

from bs4 import BeautifulSoup
from cloudscraper import create_scraper

from truelink.exceptions import ExtractionFailedException

if TYPE_CHECKING:
    import aiohttp


async def try2link_bypass(session: aiohttp.ClientSession, url: str) -> str:
    """Bypass Try2Link."""
    scraper = create_scraper(allow_brotli=False)
    resp = await asyncio.to_thread(scraper.get, url)
    soup = BeautifulSoup(resp.content, "lxml")
    
    inputs = soup.find_all("input")
    data = {inp.get("name"): inp.get("value") for inp in inputs}
    
    await asyncio.sleep(6)
    
    # Try2Link has a specific API endpoint for the final link
    async with session.post(
        "https://try2link.com/links/go",
        data=data,
        headers={"X-Requested-With": "XMLHttpRequest"}
    ) as resp:
        json_data = await resp.json()
        if "url" in json_data:
            return json_data["url"]
    
    raise ExtractionFailedException("Try2Link bypass failed")


async def gyanilinks_bypass(session: aiohttp.ClientSession, url: str) -> str:
    """Bypass GyaniLinks / GTLinks."""
    # Logic extracted from FZ repo
    async with session.get(url) as resp:
        html = await resp.text()
    
    soup = BeautifulSoup(html, "lxml")
    inputs = soup.find_all("input")
    data = {inp.get("name"): inp.get("value") for inp in inputs}
    
    await asyncio.sleep(5)
    
    domain = urlparse(url).netloc
    async with session.post(
        f"https://{domain}/links/go",
        data=data,
        headers={"X-Requested-With": "XMLHttpRequest"}
    ) as resp:
        json_data = await resp.json()
        if "url" in json_data:
            return json_data["url"]
            
    raise ExtractionFailedException("GyaniLinks bypass failed")
