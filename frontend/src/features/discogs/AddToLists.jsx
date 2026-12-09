import { useAddToCollection, useCollection } from "../collection/hooks";
import { useAddToWishlist, useWishlist } from "../wishlist/hooks";

function AddButton({
  mutation,
  releaseId,
  label,
  done,
  alreadyAdded,
  checking,
  statusError,
}) {
  const isAdded = alreadyAdded || mutation.isSuccess;

  return (
    <div className="add-to-lists__item">
      <button
        className="btn add-to-lists__button"
        disabled={mutation.isPending || isAdded || checking}
        onClick={() => mutation.mutate(releaseId)}
      >
        {isAdded ? done : label}
      </button>
      {statusError && (
        <span className="field-error" role="alert">
          Could not check list status: {statusError}
        </span>
      )}
      {mutation.isError && (
        <span className="field-error" role="alert">{mutation.error.message}</span>
      )}
    </div>
  );
}

export default function AddToLists({ releaseId }) {
  const collection = useAddToCollection();
  const wishlist = useAddToWishlist();
  const collectionQuery = useCollection();
  const wishlistQuery = useWishlist();
  const inCollection = collectionQuery.data?.some(
    (item) => item.discogs_release_id === releaseId
  ) ?? false;
  const inWishlist = wishlistQuery.data?.some(
    (item) => item.discogs_release_id === releaseId
  ) ?? false;
  const collectionStatusError =
    collectionQuery.isError && !collectionQuery.data
      ? collectionQuery.error.message
      : null;
  const wishlistStatusError =
    wishlistQuery.isError && !wishlistQuery.data
      ? wishlistQuery.error.message
      : null;

  return (
    <div className="add-to-lists">
      <AddButton
        mutation={collection}
        releaseId={releaseId}
        label="Add to Collection"
        done="In Collection"
        alreadyAdded={inCollection}
        checking={collectionQuery.isPending}
        statusError={collectionStatusError}
      />
      <AddButton
        mutation={wishlist}
        releaseId={releaseId}
        label="Add to Wishlist"
        done="On Wishlist"
        alreadyAdded={inWishlist}
        checking={wishlistQuery.isPending}
        statusError={wishlistStatusError}
      />
    </div>
  );
}
