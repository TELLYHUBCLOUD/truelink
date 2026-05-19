from __future__ import annotations

import asyncio
from typing import TYPE_CHECKING

from bs4 import BeautifulSoup

from truelink.exceptions import ExtractionFailedException

if TYPE_CHECKING:
    import aiohttp


async def gplinks_bypass(session: aiohttp.ClientSession, url: str) -> str:
    """Bypass GPlinks short links."""
    try:
        domain = "https://gplinks.co/"
        
        # Get redirect URL
        async with session.get(url, allow_redirects=False) as resp:
            if "Location" not in resp.headers:
                raise ExtractionFailedException("No redirect found in GPlinks URL")
            location = resp.headers["Location"]
            
        vid = location.split("=")[-1]
        final_url = f"{url}/?{vid}"
        
        async with session.get(final_url) as resp:
            html = await resp.text()
            
        soup = BeautifulSoup(html, "html.parser")
        go_link_elem = soup.find(id="go-link")
        if not go_link_elem:
            raise ExtractionFailedException("Could not find go-link element in GPlinks page")
            
        inputs = go_link_elem.find_all(name="input")
        data = {inp.get("name"): inp.get("value") for inp in inputs}
        
        await asyncio.sleep(10)
        
        headers = {"X-Requested-With": "XMLHttpRequest"}
        async with session.post(f"{domain}links/go", data=data, headers=headers) as resp:
            json_data = await resp.json()
            if "url" not in json_data:
                raise ExtractionFailedException("Bypassed URL not found in response")
            return json_data["url"]

    except Exception as e:
        raise ExtractionFailedException(f"Error bypassing GPlinks: {e!s}") from e
