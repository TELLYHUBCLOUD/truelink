from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.utils import transcript
from truelink.types import LinkResult

class V2LinksResolver(BaseResolver):
    DOMAINS = ["v2links.com", "v2links.de", "v2links.in"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await transcript(self.session, url, 'https://vzu.us/', 'https://newsbawa.com/', 5)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
