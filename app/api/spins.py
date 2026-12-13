from datetime import date, datetime, timezone

from fastapi import APIRouter, HTTPException, Query

from app.schemas.spins import SpinCreate, SpinResponse, TopSpinResponse
from app.services.spins_service import SpinsService


router = APIRouter(prefix="/spins", tags=["Spins"])


def current_date() -> date:
    return datetime.now(timezone.utc).date()


@router.get("/today", response_model=SpinResponse | None)
def get_today_spin(spin_date: date | None = Query(default=None)):
    service = SpinsService()
    return service.get_today(spin_date or current_date())


@router.get("/top", response_model=list[TopSpinResponse])
def get_top_spins(limit: int = Query(default=10, ge=1, le=100)):
    return SpinsService().get_top_spins(limit)


@router.post("/", response_model=SpinResponse, status_code=201)
def add_today_spin(request: SpinCreate):
    service = SpinsService()
    spin = service.add_spin(
        request.collection_item_id,
        request.spin_date or current_date(),
    )
    if spin is None:
        raise HTTPException(
            status_code=404,
            detail="Collection item not found.",
        )
    return spin
