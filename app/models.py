
from datetime import date, datetime, timezone

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    Date,
    JSON,
)

from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class CollectionItem(Base):

    __tablename__ = "collection_items"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    discogs_release_id: Mapped[int] = mapped_column(
        Integer,
        unique=True,
        nullable=False,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    artist: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    year: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    label: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    catalog_number: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    country: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    format: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    cover_image: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    genres: Mapped[list[str]] = mapped_column(
        JSON,
        nullable=False,
        default=list
    )

    date_added: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


class WishlistItem(Base):

    __tablename__ = "wishlist_items"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    discogs_release_id: Mapped[int] = mapped_column(
        Integer,
        unique=True,
        nullable=False,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    artist: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    year: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    label: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    catalog_number: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    country: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    format: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    cover_image: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    genres: Mapped[list[str]] = mapped_column(
        JSON,
        nullable=False,
        default=list
    )

    date_added: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


class SpinHistory(Base):

    __tablename__ = "spin_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    discogs_release_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True
    )

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    artist: Mapped[str] = mapped_column(String(255), nullable=False)
    cover_image: Mapped[str | None] = mapped_column(String(255), nullable=True)
    spin_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

