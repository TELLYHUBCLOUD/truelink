from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.scrapers import cinevood_scrape
from truelink.types import LinkResult

class Site1CinevoodResolver(BaseResolver):
    DOMAINS = ["1cinevood.agency", "1cinevood.biz", "1cinevood.boutique", "1cinevood.business", "1cinevood.co", "1cinevood.fyi", "1cinevood.watch"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await cinevood_scrape(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
