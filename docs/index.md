# TrueLink Documentation

Welcome to the TrueLink documentation. TrueLink is a Python library for resolving media URLs to direct download links from various file hosting services.

## Categories of Supported Sites

TrueLink organizes its resolvers into four main categories:

### 1. Shorteners
Resolvers for link shortening services like `linkvertise.com`, `gplinks.com`, `droplink.co`, `ouo.io`, and many more.

### 2. File Sharers
Resolvers for file hosting services like `terabox.com`, `mediafire.com`, `gdtot.com`, `filepress.fun`, `gofile.io`, etc.

### 3. Direct Link Generators
Resolvers for sites that host media directly or provide direct paths like `streamtape.com`, `fuckingfast.co`, etc.

### 4. Site Scrapers
Advanced resolvers that can scrape entire pages for download links, such as `cinevood.com`, `kayoanime.com`, and `1tamilmv`.

## Quick Start

```python
import asyncio
from truelink import TrueLinkResolver

async def main():
    resolver = TrueLinkResolver()
    url = "https://mediafire.com/..."

    try:
        result = await resolver.resolve(url)
        print(result)
    except Exception as e:
        print(f"Error: {e}")

asyncio.run(main())
```

See the navigation for more detailed information.
