from __future__ import annotations

import asyncio
import re
from typing import TYPE_CHECKING
from urllib.parse import urlparse
from uuid import uuid4

from bs4 import BeautifulSoup
from cloudscraper import create_scraper

from truelink.exceptions import ExtractionFailedException

if TYPE_CHECKING:
    import aiohttp


async def filepress_bypass(session: aiohttp.ClientSession, url: str) -> str:
    """Bypass FilePress links."""
    scraper = create_scraper()
    try:
        resp = await asyncio.to_thread(scraper.get, url)
        final_url = resp.url
        raw = urlparse(final_url)
        file_id = raw.path.split("/")[-1]

        json_data = {"id": file_id}
        
        async with session.post(
            f"{raw.scheme}://{raw.hostname}/api/file/telegram/downlaod/",
            headers={"Referer": f"{raw.scheme}://{raw.hostname}"},
            json=json_data,
        ) as resp:
            tg_id = await resp.json()
            
        if tg_id.get("data"):
            # This returns a tghub link or similar
            return f"https://t.me/filepress_bot/?start={tg_id['data']}"
            
        raise ExtractionFailedException("FilePress bypass failed")
    except Exception as e:
        raise ExtractionFailedException(f"Error in FilePress bypass: {e}")


async def gdtot_bypass(session: aiohttp.ClientSession, url: str, crypt: str | None = None) -> str:
    """Bypass GDTot links."""
    scraper = create_scraper()
    try:
        resp = await asyncio.to_thread(scraper.get, url)
        final_url = resp.url
        p_url = urlparse(final_url)
        file_id = final_url.split("/")[-1]

        data = {"dl": file_id}
        resp = await asyncio.to_thread(
            scraper.post, f"{p_url.scheme}://{p_url.hostname}/ddl", data=data
        )
        
        drive_link = re.findall(r"myDl\('(.*?)'\)", resp.text)
        if drive_link and "drive.google.com" in drive_link[0]:
            return drive_link[0]
            
        if crypt:
            await asyncio.to_thread(scraper.get, final_url, cookies={"crypt": crypt})
            js_script = await asyncio.to_thread(
                scraper.post, f"{p_url.scheme}://{p_url.hostname}/dld", data={"dwnld": file_id}
            )
            g_id = re.findall("gd=(.*?)&", js_script.text)
            if g_id:
                import base64
                decoded_id = base64.b64decode(str(g_id[0])).decode("utf-8")
                return f"https://drive.google.com/open?id={decoded_id}"
                
        raise ExtractionFailedException("GDTot drive link not found")
    except Exception as e:
        raise ExtractionFailedException(f"Error in GDTot bypass: {e}")


async def drivescript_bypass(session: aiohttp.ClientSession, url: str, crypt: str | None = None) -> str:
    """Bypass DriveScript based sites (HubDrive, KatDrive, etc)."""
    scraper = create_scraper()
    try:
        resp = await asyncio.to_thread(scraper.get, url)
        p_url = urlparse(url)
        file_id = url.split("/")[-1]
        
        # Try direct download first
        headers = {"x-requested-with": "XMLHttpRequest"}
        data = {"id": file_id}
        
        ajax_url = f"{p_url.scheme}://{p_url.hostname}/ajax.php?ajax=direct-download"
        resp_ajax = await asyncio.to_thread(scraper.post, ajax_url, data=data, headers=headers)
        js_query = resp_ajax.json()
        
        if str(js_query.get("code")) == "200":
            return f"{p_url.scheme}://{p_url.hostname}{js_query['file']}"
            
        if crypt:
            await asyncio.to_thread(scraper.get, url, cookies={"crypt": crypt})
            ajax_url = f"{p_url.scheme}://{p_url.hostname}/ajax.php?ajax=download"
            resp_ajax = await asyncio.to_thread(scraper.post, ajax_url, data=data, headers=headers)
            js_query = resp_ajax.json()
            if str(js_query.get("code")) == "200":
                return f"{p_url.scheme}://{p_url.hostname}{js_query['file']}"
                
        raise ExtractionFailedException("DriveScript bypass failed")
    except Exception as e:
        raise ExtractionFailedException(f"Error in DriveScript bypass: {e}")
