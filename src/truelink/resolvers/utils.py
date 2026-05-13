from __future__ import annotations

import asyncio
from typing import Any

import aiohttp
from bs4 import BeautifulSoup
from cloudscraper import create_scraper

from truelink.exceptions import ExtractionFailedException


async def transcript(
    session: aiohttp.ClientSession,
    url: str,
    domain: str,
    ref: str,
    sltime: float,
) -> str:
    """Generic bypass logic for transcript-based shorteners."""
    code = url.rstrip("/").split("/")[-1]
    useragent = (
        "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36"
    )

    async with session.get(
        f"{domain}/{code}", headers={"Referer": ref, "User-Agent": useragent}
    ) as res:
        html = await res.text()
        cookies = res.cookies

    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("title")
    if title_tag and title_tag.text == "Just a moment...":
        raise ExtractionFailedException("Unable to bypass due to Cloudflare protection")

    data = {
        inp.get("name"): inp.get("value")
        for inp in soup.find_all("input")
        if inp.get("name") and inp.get("value")
    }
    await asyncio.sleep(sltime)

    async with session.post(
        f"{domain}/links/go",
        data=data,
        headers={
            "Referer": f"{domain}/{code}",
            "X-Requested-With": "XMLHttpRequest",
            "User-Agent": useragent,
        },
        cookies=cookies,
    ) as resp:
        try:
            if "application/json" in resp.headers.get("Content-Type", ""):
                return (await resp.json())["url"]
        except Exception as e:
            raise ExtractionFailedException(f"Link extraction failed: {e!s}") from e

    raise ExtractionFailedException("Link extraction failed: No JSON response")
