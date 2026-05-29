from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.scrapers import skymovieshd_scrape
from truelink.types import LinkResult

class SkymovieshdResolver(BaseResolver):
    DOMAINS = ["skymovieshd.army", "skymovieshd.beer", "skymovieshd.blue", "skymovieshd.credit", "skymovieshd.fast", "skymovieshd.free", "skymovieshd.land", "skymovieshd.movie", "skymovieshd.pink", "skymovieshd.social", "skymovieshd.you"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await skymovieshd_scrape(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
