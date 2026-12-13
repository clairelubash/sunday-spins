from datetime import date, datetime, timezone

from sqlalchemy import func, select

from app.database import SessionLocal
from app.models import CollectionItem, SpinHistory


class SpinsService:

    def __init__(self, session_factory=SessionLocal):
        self.session_factory = session_factory

    def get_today(self, spin_date: date):
        with self.session_factory() as session:
            stmt = (
                select(SpinHistory)
                .where(SpinHistory.spin_date == spin_date)
                .order_by(SpinHistory.created_at.desc(), SpinHistory.id.desc())
                .limit(1)
            )
            return session.scalar(stmt)

    def add_spin(self, collection_item_id: int, spin_date: date):
        with self.session_factory() as session:
            item = session.get(CollectionItem, collection_item_id)
            if item is None:
                return None

            spin = SpinHistory(
                discogs_release_id=item.discogs_release_id,
                title=item.title,
                artist=item.artist,
                cover_image=item.cover_image,
                spin_date=spin_date,
                created_at=datetime.now(timezone.utc),
            )
            session.add(spin)
            session.commit()
            session.refresh(spin)
            return spin

    def get_top_spins(self, limit: int = 10):
        with self.session_factory() as session:
            stmt = (
                select(
                    SpinHistory.discogs_release_id,
                    SpinHistory.title,
                    SpinHistory.artist,
                    SpinHistory.cover_image,
                    func.count(SpinHistory.id).label("spin_count"),
                )
                .group_by(
                    SpinHistory.discogs_release_id,
                    SpinHistory.title,
                    SpinHistory.artist,
                    SpinHistory.cover_image,
                )
                .order_by(
                    func.count(SpinHistory.id).desc(),
                    SpinHistory.artist,
                    SpinHistory.title,
                )
                .limit(limit)
            )
            return session.execute(stmt).mappings().all()
