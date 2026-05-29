from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.ouo import ouo_bypass
from truelink.types import LinkResult

class OuoResolver(BaseResolver):
    DOMAINS = ["ouo.io", "ouo.press"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await ouo_bypass(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
