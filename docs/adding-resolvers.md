# Adding New Resolvers

TrueLink is designed to be easily extensible. All resolvers are located in `src/truelink/resolvers/` and are automatically discovered if they follow the required structure.

## Structure

Resolvers are categorized into subdirectories:
- `directlinks/`
- `filesharers/`
- `scrapers/`
- `shorteners/`

## Steps to add a new resolver

1. **Choose the right category** and create a new Python file in that directory (e.g., `src/truelink/resolvers/filesharers/myservice.py`).

2. **Create the resolver class**:
   Inherit from `BaseResolver` (or `AbstractShortenerResolver` for shorteners) and define the `DOMAINS` class variable.

```python
from typing import ClassVar
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult

class MyServiceResolver(BaseResolver):
    DOMAINS: ClassVar[list[str]] = ["myservice.com"]

    async def resolve(self, url: str) -> LinkResult:
        # Implementation here
        return LinkResult(url="direct_link")
```

3. **Naming Convention**:
   The class name must end with `Resolver` (e.g., `MyServiceResolver`).

4. **Automatic Registration**:
   TrueLink will automatically find and register your resolver on initialization.

## Shortener Patterns

If you are adding a shortener that follows the common "transcript" pattern, you can inherit from `AbstractShortenerResolver` and use the provided helper:

```python
from .abstract_shortener import AbstractShortenerResolver

class MyShortenerResolver(AbstractShortenerResolver):
    DOMAINS: ClassVar[list[str]] = ["myshort.link"]

    async def resolve(self, url: str) -> LinkResult:
        bypassed = await self.transcript_bypass(
            url,
            domain="https://api.myshort.link",
            referer="https://referer.com",
            wait_time=5
        )
        return LinkResult(url=bypassed)
```
