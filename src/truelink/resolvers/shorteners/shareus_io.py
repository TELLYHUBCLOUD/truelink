"""Resolver for Shareus URLs."""

from __future__ import annotations

from typing import ClassVar

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult


class ShareusResolver(BaseResolver):
    """Resolver for Shareus URLs."""

    DOMAINS: ClassVar[list[str]] = ["shareus.io", "shrslink.xyz"]

    async def resolve(self, url: str) -> LinkResult:
        """Resolve Shareus URL."""
        domain = "https://api.shrslink.xyz"
        code = url.split('/')[-1]
        headers = {
            'User-Agent': self.USER_AGENT,
            'Origin': 'https://shareus.io',
        }
        api = f"{domain}/v?shortid={code}&initial=true&referrer="

        async with await self._get(api, headers=headers) as resp:
            data = await resp.json()
            id = data.get('sid')

        if id:
            api_2 = f"{domain}/get_link?sid={id}"
            async with await self._get(api_2, headers=headers) as resp:
                res_data = await resp.json()
                destination = res_data.get('link_info', {}).get('destination')
                if destination:
                    return LinkResult(url=destination)
                else:
                    self._raise_extraction_failed("Link extraction failed")
        else:
            self._raise_extraction_failed("ID Error")

        return LinkResult(url=url)
