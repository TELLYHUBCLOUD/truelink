"""Resolver for CineVood URLs."""

from __future__ import annotations

import re
from typing import ClassVar

from bs4 import BeautifulSoup

from truelink.resolvers.base import BaseResolver
from truelink.types import FileItem, FolderResult


class CinevoodResolver(BaseResolver):
    """Resolver for CineVood URLs."""

    DOMAINS: ClassVar[list[str]] = [
        "cinevood.com", "cinevood.live", "cinevood.me", "cinevood.pw",
        "cinevood.ink", "cinevood.art", "cinevood.cc", "cinevood.icu",
        "cinevood.onl", "cinevood.legal", "1cinevood.co", "1cinevood.business",
        "1cinevood.agency", "1cinevood.boutique", "1cinevood.fyi", "1cinevood.biz",
        "1cinevood.watch"
    ]

    async def resolve(self, url: str) -> FolderResult:
        """Resolve CineVood URL."""
        async with await self._get(url) as resp:
            html = await resp.text()

        soup = BeautifulSoup(html, "html.parser")
        titles = soup.select("h6")
        post_title = soup.title.string.strip() if soup.title else "CineVood"

        contents = []
        for title in titles:
            title_text = title.text.strip()

            # Find all relevant links after this title
            # In the original bot, it looks for the first of each type.
            # Here we will collect them as FileItems

            links = title.find_next_siblings("a", limit=10)
            # Filter for known hosters
            for link in links:
                href = link.get("href", "")
                if any(x in href.lower() for x in ["gdtot", "multiup", "filepress", "gdflix", "kolop", "zipylink"]):
                    contents.append(
                        FileItem(
                            url=href,
                            filename=f"{title_text} ({link.text.strip()})",
                            path=title_text
                        )
                    )

        return FolderResult(title=post_title, contents=contents)
