from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult

class Movies4UResolver(BaseResolver):
    DOMAINS = ["movies4u.army", "movies4u.care", "movies4u.claims", "movies4u.contact", "movies4u.fans", "movies4u.forex", "movies4u.fund", "movies4u.health", "movies4u.kitchen", "movies4u.mba", "movies4u.nexus", "movies4u.promo", "movies4u.rentals", "movies4u.rip", "movies4u.style"]

    async def resolve(self, url: str) -> LinkResult:
        async with self.session.get(url, allow_redirects=True) as resp:
            bypassed_url = str(resp.url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
