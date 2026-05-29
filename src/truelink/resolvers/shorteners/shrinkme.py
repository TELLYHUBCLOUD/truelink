from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult

class ShrinkmeResolver(BaseResolver):
    DOMAINS = ["shrinkme.cc", "shrinkme.click", "shrinkme.dev", "shrinkme.info", "shrinkme.ink", "shrinkme.io", "shrinkme.me", "shrinkme.org", "shrinkme.pro", "shrinkme.site", "shrinkme.top", "shrinkme.vip"]

    async def resolve(self, url: str) -> LinkResult:
        async with self.session.get(url, allow_redirects=True) as resp:
            bypassed_url = str(resp.url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
