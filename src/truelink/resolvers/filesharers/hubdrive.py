from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.filesharers import drivescript_bypass
from truelink.types import LinkResult

class HubdriveResolver(BaseResolver):
    DOMAINS = ["hubdrive.cc", "hubdrive.cloud", "hubdrive.icu", "hubdrive.in", "hubdrive.lat", "hubdrive.life", "hubdrive.me", "hubdrive.my", "hubdrive.one", "hubdrive.space", "hubdrive.wales"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await drivescript_bypass(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
