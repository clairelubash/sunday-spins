import requests

from fastapi import APIRouter, HTTPException, Query

from app.services.collection_service import CollectionService
from app.services.discogs_service import DiscogsService

from app.schemas.collection import (
    CollectionItemResponse, 
    CollectionItemCreate
)


router = APIRouter(
    prefix="/collection",
    tags=["Collection"]
)


@router.get(
    "/",
    response_model=list[CollectionItemResponse]
)
def get_collection(
    q: str | None = Query(default=None)
):
    """
    Retrieve all collection items.
    """

    service = CollectionService()

    if q and q.strip():
        records = service.search_collection(q.strip())
    else:
        records = service.get_collection()

    return records


@router.get(
    "/{item_id}",
    response_model=CollectionItemResponse
)
def get_collection_item(item_id: int):
    """
    Retrieve an individual collection item.
    """

    service = CollectionService()

    item = service.get_item(item_id)

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Collection item not found."
        )

    return item


@router.post(
    "/",
    response_model=CollectionItemResponse,
    status_code=201
)
def add_to_collection(request: CollectionItemCreate):
    """
    Retrieve a Discogs release and add it to the collection.
    """

    discogs_release_id = request.discogs_release_id

    discogs = DiscogsService()
    collection = CollectionService()

    try:

        # retrieve complete release information
        release_data = discogs.get_release(
            discogs_release_id
        )

        # normalize the discogs response
        normalized_release = discogs.normalize_release(
            release_data
        )

        # store the release
        item_id = collection.add_release(
            normalized_release
        )

        return collection.get_item(item_id)

    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )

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


@router.delete(
    "/{item_id}", 
    status_code=204
)
def remove_from_collection(item_id: int):
    """
    Remove an item from the collection.
    """

    service = CollectionService()

    removed = service.remove_item(item_id)

    if not removed:
        raise HTTPException(
            status_code=404,
            detail="Collection item not found."
        )

    return None

