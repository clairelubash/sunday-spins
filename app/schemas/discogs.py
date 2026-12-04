
from pydantic import BaseModel


class DiscogsSearchResult(BaseModel):

    id: int
    title: str
    year: int | None = None
    country: str | None = None
    label: list[str] = []
    format: list[str] = []
    cover_image: str | None = None
    thumb: str | None = None


class DiscogsPagination(BaseModel):

    page: int
    pages: int
    per_page: int
    items: int


class DiscogsSearchResponse(BaseModel):

    results: list[DiscogsSearchResult]
    pagination: DiscogsPagination | None = None
