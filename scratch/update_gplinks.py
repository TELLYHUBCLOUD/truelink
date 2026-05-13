import os

domains = ["gplinks.com", "gplinks.in", "gplinks.co", "gplinks.pro"]

TEMPLATE = """from __future__ import annotations

from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.engines.gplinks import gplinks_bypass

class {ClassName}Resolver(BaseResolver):
    DOMAINS = ["{domain}"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await gplinks_bypass(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(
            url=bypassed_url,
            filename=filename,
            size=size,
            mime_type=mime_type,
        )
"""

for domain in domains:
    class_name = "".join([part.capitalize() for part in domain.split('.')])
    content = TEMPLATE.format(ClassName=class_name, domain=domain)
    file_path = f"src/truelink/resolvers/shorteners/{domain.replace('.', '_')}.py"
    with open(file_path, 'w') as f:
        f.write(content)
