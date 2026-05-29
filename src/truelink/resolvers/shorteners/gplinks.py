from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.gplinks import gplinks_bypass
from truelink.types import LinkResult

class GplinksResolver(BaseResolver):
    DOMAINS = ["gplinks.co", "gplinks.com", "gplinks.in", "gplinks.pro"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await gplinks_bypass(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
