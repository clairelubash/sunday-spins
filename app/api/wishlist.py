import requests

from fastapi import APIRouter, HTTPException

from app.schemas.collection import (
    CollectionItemCreate,
    CollectionItemResponse
)
from app.schemas.wishlist import WishlistItemResponse

from app.services.discogs_service import DiscogsService
from app.services.wishlist_service import (
    WishlistService
)
from app.services.collection_service import CollectionService


router = APIRouter(prefix="/wishlist", tags=["Wishlist"])


@router.get(
    "/", 
    response_model=list[WishlistItemResponse]
)
def get_wishlist():
    """
    Retrieve all items in the user's wishlist.
    """
    service = WishlistService()
    return service.get_wishlist()


@router.post(
    "/", 
    response_model=WishlistItemResponse, 
    status_code=201
)
def add_to_wishlist(request: CollectionItemCreate):
    """
    Add a record to the user's wishlist.
    """
    try:
        discogs = DiscogsService()

        release_data = discogs.get_release(
            request.discogs_release_id
        )

        normalized_release = discogs.normalize_release(release_data)

        service = WishlistService()
        item_id = service.add_to_wishlist(normalized_release)

        return service.get_item(item_id)

    except Exception as e:
        raise HTTPException(detail=str(e))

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
def remove_from_wishlist(item_id: int):
    """
    Remove a record from the user's wishlist.
    """
    service = WishlistService()
    removed = service.remove_from_wishlist(item_id)

    if not removed:
        raise HTTPException(
            status_code=404,
            detail="Wishlist item not found."
        )

    return None


@router.post(
    "/{item_id}/move-to-collection",
    response_model=CollectionItemResponse
)
def move_to_collection(item_id: int):
    """
    Move a record from the wishlist to the collection.
    """
    wishlist = WishlistService()

    try:
        collection_item_id = wishlist.move_to_collection(item_id)

        collection = CollectionService()
        return collection.get_item(collection_item_id)

    except Exception as e:
        raise HTTPException(detail=str(e))
