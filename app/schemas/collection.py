from datetime import datetime

from pydantic import (
    BaseModel, 
    ConfigDict, 
    Field
)

class CollectionItemCreate(BaseModel):
    discogs_release_id: int = Field(gt=0)


class CollectionItemResponse(BaseModel):

    id: int
    discogs_release_id: int
    title: str
    artist: str
    year: int | None
    label: str | None
    catalog_number: str | None
    country: str | None
    format: str | None
    cover_image: str | None = None
    date_added: datetime

    model_config = ConfigDict(from_attributes=True)
