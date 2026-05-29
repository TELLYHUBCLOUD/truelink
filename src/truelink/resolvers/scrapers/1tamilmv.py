from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.scrapers import tamilmv_scrape
from truelink.types import LinkResult

class Site1TamilmvResolver(BaseResolver):
    DOMAINS = ["1tamilmv.army", "1tamilmv.band", "1tamilmv.best", "1tamilmv.blue", "1tamilmv.boo", "1tamilmv.cab", "1tamilmv.center", "1tamilmv.cymru", "1tamilmv.dev", "1tamilmv.do", "1tamilmv.dog", "1tamilmv.earth", "1tamilmv.esq", "1tamilmv.farm", "1tamilmv.fi", "1tamilmv.frl", "1tamilmv.gd", "1tamilmv.gratis", "1tamilmv.gripe", "1tamilmv.gy", "1tamilmv.haus", "1tamilmv.immo", "1tamilmv.ist", "1tamilmv.kim", "1tamilmv.kiwi", "1tamilmv.lc", "1tamilmv.ltd", "1tamilmv.mba", "1tamilmv.moi", "1tamilmv.ms", "1tamilmv.onl", "1tamilmv.pet", "1tamilmv.pink", "1tamilmv.rest", "1tamilmv.rodeo", "1tamilmv.rsvp", "1tamilmv.se", "1tamilmv.soy", "1tamilmv.tube", "1tamilmv.vc"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await tamilmv_scrape(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
