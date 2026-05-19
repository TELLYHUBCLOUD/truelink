from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.utils import transcript

class IndianshortnerComResolver(BaseResolver):
    DOMAINS = ["indianshortner.com"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await transcript(self.session, url, "https://indianshortner.com/", "https://moddingzone.in/", 5)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
