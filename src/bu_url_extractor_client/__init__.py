from typing import Literal

from httpx2 import AsyncClient
from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class ExtractedLink(BaseModel):
    """A single link discovered on the page."""

    model_config = ConfigDict(extra="ignore")

    url: HttpUrl = Field(..., description="The link target (absolute URL).")
    text: str = Field(..., description="Anchor text as rendered on the page.")
    count: int = Field(..., ge=1, description="How many times this link appeared.")


class URLExtractorResponse(BaseModel):
    """Body returned by POST /api/tools/url-extractor."""

    model_config = ConfigDict(
        extra="ignore",
        populate_by_name=True,
    )

    links: list[ExtractedLink] = Field(
        default_factory=list,
        description="Links found on the page.",
    )
    truncated: bool = Field(
        False,
        description="True if the link list was cut off (e.g. max-links limit hit).",
    )
    final_url: HttpUrl = Field(
        ...,
        alias="finalUrl",
        description="The URL actually fetched after any redirects.",
    )
    mode: Literal["http", "browser"] = Field(
        ...,
        description="Echoes the fetch strategy used by the server.",
    )


class URLExtractorClient:
    def __init__(
        self,
        client: AsyncClient,
        path: str = "/api/tools/url-extractor",
    ) -> None:
        self.client = client
        self.path = path

    async def extract(
        self, url: str, mode: Literal["http", "browser"]
    ) -> URLExtractorResponse:
        req_json = {"url": url, "mode": mode}
        resp = await self.client.post(self.path, json=req_json)
        resp.raise_for_status()
        return URLExtractorResponse.model_validate(resp.json())
