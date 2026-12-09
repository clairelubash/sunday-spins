from sqlalchemy import select

from app.database import SessionLocal
from app.models import CollectionItem, WishlistItem


class WishlistService:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def get_wishlist(self):
        """
        Retrieve all items in the wishlist.
        """
        with self.session_factory() as session:
            stmt = select(WishlistItem).order_by(
                WishlistItem.artist,
                WishlistItem.title
            )

            return session.scalars(stmt).all()

    def get_item(self, item_id: int):
        """
        Retrieve an individual item from the wishlist by its ID.
        """
        with self.session_factory() as session:
            return session.get(WishlistItem, item_id)

    def add_to_wishlist(self, release_data: dict) -> int:
        """
        Add a record to the user's wishlist.
        """
        with self.session_factory() as session:
            existing = session.scalar(
                select(WishlistItem).where(
                    WishlistItem.discogs_release_id
                    == release_data["discogs_release_id"]
                )
            )

            if existing:
                raise ValueError(
                    "This release is already in your wishlist."
                )

            item = WishlistItem(**release_data)

            session.add(item)
            session.commit()
            session.refresh(item)

            return item.id

    def remove_from_wishlist(self, item_id: int) -> bool:
        """
        Remove a record from the user's wishlist.
        """
        with self.session_factory() as session:
            item = session.get(WishlistItem, item_id)

            if item:
                session.delete(item)
                session.commit()
                return True
            return False

    def move_to_collection(self, item_id: int) -> int:
        """
        Move a record from the wishlist to the collection.
        """
        with self.session_factory() as session:
            with session.begin():
                wishlist_item = session.get(WishlistItem, item_id)

                if wishlist_item is None:
                    raise ValueError(
                        "Wishlist item not found."
                    )

                existing = session.scalar(
                    select(CollectionItem).where(
                        CollectionItem.discogs_release_id
                        == wishlist_item.discogs_release_id
                    )
                )

                if existing:
                    raise ValueError(
                        "This release is already in your collection."
                    )

                # copy the release metadata into a new collection item
                collection_item = CollectionItem(
                    discogs_release_id=wishlist_item.discogs_release_id,
                    title=wishlist_item.title,
                    artist=wishlist_item.artist,
                    year=wishlist_item.year,
                    label=wishlist_item.label,
                    catalog_number=wishlist_item.catalog_number,
                    country=wishlist_item.country,
                    format=wishlist_item.format,
                    cover_image=wishlist_item.cover_image,
                    genres=wishlist_item.genres
                )

                session.add(collection_item)
                session.flush()

                collection_item_id = collection_item.id

                # remove the wishlist entry
                session.delete(wishlist_item)

            return collection_item_id

