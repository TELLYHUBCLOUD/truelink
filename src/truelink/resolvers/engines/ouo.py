from __future__ import annotations

import re
from typing import TYPE_CHECKING
from urllib.parse import urlparse

from bs4 import BeautifulSoup

from truelink.exceptions import ExtractionFailedException

if TYPE_CHECKING:
    import aiohttp


async def ouo_bypass(session: aiohttp.ClientSession, url: str) -> str:
    """Bypass Ouo.io / Ouo.press links."""
    temp_url = url.replace("ouo.io", "ouo.press")
    parsed = urlparse(temp_url)
    file_id = temp_url.split("/")[-1]
    
    headers = {
        "Authority": "ouo.press",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8",
        "Cache-Control": "max-age=0",
        "Referer": "http://www.google.com/ig/adde?moduleurl=",
        "Upgrade-Insecure-Requests": "1",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
    }
    
    async with session.get(temp_url, headers=headers) as resp:
        content = await resp.text()
    
    next_url = f"{parsed.scheme}://{parsed.hostname}/go/{file_id}"

    # Ouo typically has two steps
    for _ in range(2):
        soup = BeautifulSoup(content, "lxml")
        form = soup.form
        if not form:
            break
            
        inputs = form.find_all("input", {"name": re.compile(r"token$")})
        data = {inp.get("name"): inp.get("value") for inp in inputs}
        
        # Ouo might need reCAPTCHA V3. For now we assume it's bypassed or handled.
        # FZ repo uses a recaptchaV3() helper. 
        # If it fails, we might need a more advanced solver.
        
        async with session.post(
            next_url,
            data=data,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            allow_redirects=False
        ) as resp:
            if "Location" in resp.headers:
                return resp.headers["Location"]
            content = await resp.text()
            next_url = f"{parsed.scheme}://{parsed.hostname}/xreallcygo/{file_id}"

    raise ExtractionFailedException("Ouo bypass failed")
