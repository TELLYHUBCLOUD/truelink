from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult

class HubcloudResolver(BaseResolver):
    DOMAINS = ["hubcloud.art", "hubcloud.club", "hubcloud.dad", "hubcloud.day", "hubcloud.fit", "hubcloud.fo", "hubcloud.foo", "hubcloud.fyi", "hubcloud.in", "hubcloud.link", "hubcloud.lol", "hubcloud.me", "hubcloud.one", "hubcloud.tel", "hubcloud.vip", "hubcloud.work"]

    async def resolve(self, url: str) -> LinkResult:
        async with self.session.get(url, allow_redirects=True) as resp:
            bypassed_url = str(resp.url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
