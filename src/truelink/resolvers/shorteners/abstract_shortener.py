"""Abstract base class for shortener resolvers."""

from __future__ import annotations

import asyncio
from typing import ClassVar

from bs4 import BeautifulSoup

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult


class AbstractShortenerResolver(BaseResolver):
    """Abstract base class for shortener resolvers with common bypass patterns."""

    DOMAINS: ClassVar[list[str]] = []

    async def transcript_bypass(
        self,
        url: str,
        domain: str,
        referer: str,
        wait_time: float,
        user_agent: str | None = None
    ) -> str:
        """
        Bypass shorteners using the common transcript pattern.

        Args:
            url: The short URL to bypass
            domain: The base domain for the bypass API
            referer: The referer URL required by the shortener
            wait_time: The time to wait before requesting the final link
            user_agent: Optional custom User-Agent

        Returns:
            The bypassed direct URL
        """
        code = url.rstrip("/").split("/")[-1]
        headers = {
            'Referer': referer,
            'User-Agent': user_agent or self.USER_AGENT
        }

        async with await self._get(f"{domain}/{code}", headers=headers) as res:
            html = await res.text()
            cookies = res.cookies

        soup = BeautifulSoup(html, "html.parser")
        title_tag = soup.find('title')
        if title_tag and title_tag.text == 'Just a moment...':
            self._raise_extraction_failed("Cloudflare protection detected")

        data = {
            inp.get('name'): inp.get('value')
            for inp in soup.find_all('input')
            if inp.get('name') and inp.get('value')
        }

        await asyncio.sleep(wait_time)

        post_headers = {
            'Referer': f"{domain}/{code}",
            'X-Requested-With': 'XMLHttpRequest',
            'User-Agent': user_agent or self.USER_AGENT
        }

        async with await self._post(
            f"{domain}/links/go",
            data=data,
            headers=post_headers,
            cookies=cookies
        ) as resp:
            try:
                if 'application/json' in resp.headers.get('Content-Type', ''):
                    json_data = await resp.json()
                    return json_data['url']
                else:
                    self._raise_extraction_failed("Invalid response content type")
            except Exception as e:
                self._raise_extraction_failed(f"Link extraction failed: {e!s}")

        return ""

    async def resolve(self, url: str) -> LinkResult:
        """Default resolve method for shorteners."""
        # This will be overridden by subclasses or they will call specific bypass methods
        self._raise_extraction_failed("Not implemented")
