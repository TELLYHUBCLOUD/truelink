from __future__ import annotations

import re
import asyncio
from typing import TYPE_CHECKING
from bs4 import BeautifulSoup
from cloudscraper import create_scraper

from truelink.exceptions import ExtractionFailedException

if TYPE_CHECKING:
    import aiohttp


async def cinevood_scrape(session: aiohttp.ClientSession, url: str) -> str:
    """Scrape CineVood for links."""
    scraper = create_scraper()
    resp = await asyncio.to_thread(scraper.get, url)
    soup = BeautifulSoup(resp.content, "lxml")
    
    # CineVood often has multiple links. We pick the first one that looks like a bypassable host.
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if any(x in href for x in ["gdflix", "filepress", "hubcloud", "gdtot"]):
            return href
            
    raise ExtractionFailedException("No bypassable links found in CineVood")


async def skymovieshd_scrape(session: aiohttp.ClientSession, url: str) -> str:
    """Scrape SkyMoviesHD for links."""
    scraper = create_scraper()
    resp = await asyncio.to_thread(scraper.get, url)
    soup = BeautifulSoup(resp.content, "lxml")
    
    # SkyMoviesHD has download links in a specific container
    links = soup.find_all("a", href=re.compile(r"howtoblog|links|download"))
    if links:
        return links[0]["href"]
        
    raise ExtractionFailedException("No download links found in SkyMoviesHD")


async def tamilmv_scrape(session: aiohttp.ClientSession, url: str) -> str:
    """Scrape 1TamilMV for magnet or download links."""
    scraper = create_scraper()
    resp = await asyncio.to_thread(scraper.get, url)
    soup = BeautifulSoup(resp.content, "lxml")
    
    # Look for magnets or direct links
    magnet = soup.find("a", href=re.compile(r"magnet:\?xt=urn:btih:"))
    if magnet:
        return magnet["href"]
        
    raise ExtractionFailedException("No magnet links found in TamilMV")
