from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.engines.scrapers import skymovieshd_scrape

class SkymovieshdSocialResolver(BaseResolver):
    DOMAINS = ["skymovieshd.social"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await skymovieshd_scrape(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
