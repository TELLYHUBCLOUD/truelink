from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.resolvers.engines.filesharers import filepress_bypass
from truelink.types import LinkResult


class FilepressResolver(BaseResolver):
    DOMAINS = ["filepress.boats", "filepress.bond", "filepress.cfd", "filepress.click", "filepress.clik", "filepress.cloud", "filepress.dad", "filepress.fun", "filepress.icu", "filepress.ink", "filepress.life", "filepress.live", "filepress.lol", "filepress.online", "filepress.rest", "filepress.sbs", "filepress.shop", "filepress.skin", "filepress.space", "filepress.store", "filepress.today", "filepress.top", "filepress.wiki"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await filepress_bypass(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
