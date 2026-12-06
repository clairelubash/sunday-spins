
import requests

from fastapi import (
    APIRouter, 
    HTTPException, 
    Query
)

from app.services.discogs_service import DiscogsService
from app.schemas.discogs import DiscogsSearchResponse


router = APIRouter(
    prefix="/discogs",
    tags=["Discogs"]
)


@router.get(
    "/search",
    response_model=DiscogsSearchResponse
)
def search_releases(
    q: str = Query(..., min_length=2),
    page: int = Query(1, ge=1)
):
    """
    Search Discogs for vinyl releases.
    """

    try:
        discogs = DiscogsService()

        response = discogs.search_releases(
            query=q,
            page=page
        )

        return {
            "results": response.get("results", []),
            "pagination": response.get("pagination")
        }

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with Discogs."
        )


@router.get("/releases/{release_id}")
def get_release(release_id: int):
    """
    Retrieve complete release details from Discogs.
    """

    try:
        discogs = DiscogsService()

        return discogs.get_release(release_id)

    except requests.HTTPError as e:

        if e.response is not None and e.response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Discogs release not found."
            )

        raise HTTPException(
            status_code=502,
            detail="Unable to retrieve release from Discogs."
        )

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with Discogs."
        )

@router.get(
    "/top_releases",
    response_model=DiscogsSearchResponse
)
def get_top_releases(
    page: int = Query(1, ge=1)
):
    """
    Search Discogs for top vinyl releases for current year.
    """

    try:
        discogs = DiscogsService()

        response = discogs.get_top_releases(
            page=page
        )

        return {
            "results": response.get("results", []),
            "pagination": response.get("pagination")
        }

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to communicate with Discogs."
        )
