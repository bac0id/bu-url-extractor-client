# bu-url-extractor-client

Python client for [URL Extractor provided by Browser Use](https://browser-use.com/tools/url-extractor).

## Quick Start

### Install

```shell
uv add bu-url-extractor-client
```

### Script Example

```python
import asyncio

from httpx2 import AsyncClient

from bu_url_extractor_client import URLExtractorClient


async def main() -> None:
    async with AsyncClient(
        base_url="https://browser-use.com",
        headers={"origin": "https://browser-use.com"},
        timeout=60,
    ) as client:
        extractor = URLExtractorClient(client)
        resp = await extractor.extract(url="https://www.python.org/", mode="http")
        print(f"Found {len(resp.links)} link(s):")
        for link in resp.links:
            # url=HttpUrl('https://docs.python.org/') text='Docs' count=2
            # url=HttpUrl('https://www.python.org/community/') text='Community' count=3
            # ...
            print(link)


if __name__ == "__main__":
    asyncio.run(main())
```

## API Schema for Reference

### Request

```shell
curl -H 'origin: https://browser-use.com' \
  --json '{"url":"https://www.python.org/","mode":"http"}' \
  'https://browser-use.com/api/tools/url-extractor'
```

### Response

```json
{
  "links": [
    {
      "url": "https://docs.python.org/",
      "text": "Docs",
      "count": 2
    },
    {
      "url": "https://www.python.org/community/",
      "text": "Community",
      "count": 3
    }
  ],
  "truncated": false,
  "finalUrl": "https://www.python.org/",
  "mode": "http"
}
```
