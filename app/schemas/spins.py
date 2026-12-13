from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.utils import normalize_artist_name


class SpinCreate(BaseModel):
    collection_item_id: int = Field(gt=0)
    spin_date: date | None = None


class SpinResponse(BaseModel):
    id: int
    discogs_release_id: int
    title: str
    artist: str
    cover_image: str | None
    spin_date: date
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @field_validator("artist")
    @classmethod
    def strip_discogs_disambiguation(cls, value: str) -> str:
        return normalize_artist_name(value)


class TopSpinResponse(BaseModel):
    discogs_release_id: int
    title: str
    artist: str
    cover_image: str | None
    spin_count: int

    @field_validator("artist")
    @classmethod
    def strip_discogs_disambiguation(cls, value: str) -> str:
        return normalize_artist_name(value)
