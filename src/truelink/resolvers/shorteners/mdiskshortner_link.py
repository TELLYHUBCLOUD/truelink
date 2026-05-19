from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.utils import transcript

class MdiskshortnerLinkResolver(BaseResolver):
    DOMAINS = ["mdiskshortner.link"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await transcript(self.session, url, "https://mdisk.pro", "https://www.meclipstudy.in/", 5)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
