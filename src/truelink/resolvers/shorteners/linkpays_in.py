from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.utils import transcript

class LinkpaysInResolver(BaseResolver):
    DOMAINS = ["linkpays.in"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await transcript(self.session, url, "https://tech.smallinfo.in/Gadget/", "https://finance.filmypoints.in/", 6)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
