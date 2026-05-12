"""Resolver for KayoAnime URLs."""

from __future__ import annotations

from typing import ClassVar
from urllib.parse import urlparse

from bs4 import BeautifulSoup

from truelink.resolvers.base import BaseResolver
from truelink.types import FileItem, FolderResult


class KayoanimeResolver(BaseResolver):
    """Resolver for KayoAnime URLs."""

    DOMAINS: ClassVar[list[str]] = ["kayoanime.com"]

    async def resolve(self, url: str) -> FolderResult:
        """Resolve KayoAnime URL."""
        async with await self._get(url) as resp:
            html = await resp.text()

        soup = BeautifulSoup(html, "html.parser")
        post_title = soup.title.string.strip() if soup.title else "KayoAnime"

        gdlinks = soup.select('a[href*="drive.google.com"], a[href*="tinyurl"]')
        contents = []

        for gd in gdlinks:
            link = gd.get("href", "")
            if "tinyurl" in link:
                # Following tinyurl can be slow, but it was in the original bot
                # For now, we just add the link.
                pass

            contents.append(
                FileItem(
                    url=link,
                    filename=gd.string or "GDrive Link",
                    path=""
                )
            )

        return FolderResult(title=post_title, contents=contents)
