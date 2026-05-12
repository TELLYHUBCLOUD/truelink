"""Resolver for ouo.io and ouo.press URLs."""

from __future__ import annotations

import re
from typing import ClassVar
from urllib.parse import urlparse

from bs4 import BeautifulSoup
try:
    from curl_cffi.requests import Session as cSession
except ImportError:
    cSession = None

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult


class OuoResolver(BaseResolver):
    """Resolver for ouo.io and ouo.press URLs."""

    DOMAINS: ClassVar[list[str]] = ["ouo.io", "ouo.press"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve ouo.io URL."""
        if not cSession:
            self._raise_extraction_failed("curl_cffi is required for Ouo bypass")

        tempurl = url.replace("ouo.io", "ouo.press")
        p = urlparse(tempurl)
        id = tempurl.split("/")[-1]

        client = cSession(
            headers={
                "authority": "ouo.press",
                "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                "accept-language": "en-GB,en-US;q=0.9,en;q=0.8",
                "cache-control": "max-age=0",
                "referer": "http://www.google.com/ig/adde?moduleurl=",
                "upgrade-insecure-requests": "1",
            }
        )

        # curl_cffi is synchronous in the way it was used in silentdemon_bot.
        # For a truly async library we should ideally use its async support if available,
        # or run in a thread. For now, following the ported logic.

        res = client.get(tempurl, impersonate="chrome110")
        next_url = f"{p.scheme}://{p.hostname}/go/{id}"

        for _ in range(2):
            if res.headers.get("Location"):
                break
            bs4 = BeautifulSoup(res.content, "lxml")
            inputs = bs4.form.findAll("input", {"name": re.compile(r"token$")})
            data = {inp.get("name"): inp.get("value") for inp in inputs}

            # Recaptcha bypass was call recaptchaV3() in silentdemon_bot
            # This requires a specific setup. Placeholder for now.
            # data["x-token"] = await recaptchaV3()

            res = client.post(
                next_url,
                data=data,
                headers={"content-type": "application/x-www-form-urlencoded"},
                allow_redirects=False,
                impersonate="chrome110",
            )
            next_url = f"{p.scheme}://{p.hostname}/xreallcygo/{id}"

        final_url = res.headers.get("Location")
        if not final_url:
            self._raise_extraction_failed("Failed to get Location header from Ouo")

        return LinkResult(url=final_url)
