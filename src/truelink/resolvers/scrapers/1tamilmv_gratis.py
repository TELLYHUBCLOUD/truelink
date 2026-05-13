from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.engines.scrapers import tamilmv_scrape

class Site1tamilmvGratisResolver(BaseResolver):
    DOMAINS = ["1tamilmv.gratis"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await tamilmv_scrape(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
