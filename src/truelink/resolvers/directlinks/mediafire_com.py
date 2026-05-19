from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.engines.directlinks import mediafire_bypass

class MediafireComResolver(BaseResolver):
    DOMAINS = ["mediafire.com"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await mediafire_bypass(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
