import asyncio
import sys
import os

# Add src to path
sys.path.append(os.path.abspath("src"))

from truelink import TrueLinkResolver

async def test_new_resolvers():
    resolver = TrueLinkResolver()
    domains = resolver.get_supported_domains()
    print(f"Total supported domains: {len(domains)}")

    # Check representative domains from each category
    categories_to_check = {
        "Shortener (Transcript)": "link4earn.com",
        "Shortener (Unique)": "ouo.io",
        "File Sharer (Legacy)": "mediafire.com",
        "File Sharer (New)": "gdtot.com",
        "Direct Link": "streamtape.com",
        "Scraper": "cinevood.com"
    }

    for category, domain in categories_to_check.items():
        is_supported = resolver.is_supported(f"https://{domain}/test")
        print(f"Checking {category} ({domain}): {'Supported' if is_supported else 'NOT SUPPORTED'}")
        if not is_supported:
            print(f"Error: {domain} should be supported!")
            sys.exit(1)

    print("\nAll representative domains are correctly registered.")

if __name__ == "__main__":
    asyncio.run(test_new_resolvers())
