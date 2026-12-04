from sqlalchemy import select

from app.database import SessionLocal
from app.models import CollectionItem


class CollectionService:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def add_release(self, release_data: dict):
        """
        Add a record to the user's collection. 
        """
        with self.session_factory() as session:

            existing = session.scalar(
                select(CollectionItem).where(
                    CollectionItem.discogs_release_id == release_data["discogs_release_id"]
                )
            )

            if existing:
                raise ValueError(
                    "This record is already in your collection."
                )

            item = CollectionItem(**release_data)

            session.add(item)
            session.commit()
            session.refresh(item)

            return item.id

    def get_collection(self):
        """
        Retrieve all items in the collection.
        """
        with self.session_factory() as session:
            stmt = select(CollectionItem).order_by(
                CollectionItem.artist,
                CollectionItem.title
            )

            return session.scalars(stmt).all()

    def get_item(self, item_id: int):
        """
        Retrieve an individual item from the collection by its ID.
        """
        with self.session_factory() as session:
            return session.get(CollectionItem, item_id)

    def search_collection(self, query: str):
        """
        Search the collection by album title or artist.
        """
        with self.session_factory() as session:
            stmt = (
                    select(CollectionItem)
                    .where(
                        CollectionItem.title.ilike(f"%{query}%")
                        | CollectionItem.artist.ilike(f"%{query}%")
                    )
                    .order_by(CollectionItem.artist, CollectionItem.title)
                )
            
        return session.scalars(stmt).all()

    def remove_item(self, item_id: int):
        """
        Remove a record from the user's collection.
        """
        with self.session_factory() as session:
            item = session.get(CollectionItem, item_id)

            if item:
                session.delete(item)
                session.commit()
                return True
            return False
