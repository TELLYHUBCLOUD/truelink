from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.engines.gplinks import gplinks_bypass

class GplinksProResolver(BaseResolver):
    DOMAINS = ["gplinks.pro"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await gplinks_bypass(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
