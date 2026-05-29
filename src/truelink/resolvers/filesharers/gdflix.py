from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult

class GdflixResolver(BaseResolver):
    DOMAINS = ["gdflix.app", "gdflix.cc", "gdflix.cfd", "gdflix.co", "gdflix.com", "gdflix.dad", "gdflix.dadfile", "gdflix.das", "gdflix.dev", "gdflix.get", "gdflix.icu", "gdflix.ink", "gdflix.life", "gdflix.live", "gdflix.lol", "gdflix.me", "gdflix.net", "gdflix.new", "gdflix.one", "gdflix.pro", "gdflix.rest", "gdflix.top"]

    async def resolve(self, url: str) -> LinkResult:
        async with self.session.get(url, allow_redirects=True) as resp:
            bypassed_url = str(resp.url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
