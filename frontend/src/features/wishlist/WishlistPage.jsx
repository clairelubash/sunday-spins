import { useState } from "react";
import { Link } from "react-router-dom";
import PageHeader from "../../components/PageHeader";
import RecordGrid from "../../components/RecordGrid";
import RecordSort from "../../components/RecordSort";
import { useMoveToCollection, useRemoveFromWishlist, useWishlist } from "./hooks";

export default function WishlistPage() {
  const [sortBy, setSortBy] = useState("artist");
  const query = useWishlist();
  const move = useMoveToCollection();
  const remove = useRemoveFromWishlist();

  return (
    <>
      <PageHeader title="Wishlist">
        <RecordSort value={sortBy} onChange={setSortBy} />
      </PageHeader>
      <RecordGrid
        query={query}
        emptyMessage="Your wishlist is empty. Use Search for Records to add one."
        sortBy={sortBy}
        renderActions={(record) => (
          <div className="wishlist__card-actions">
            <div className="wishlist__main-actions">
              <Link
                className="btn record__details"
                to={`/releases/${record.discogs_release_id ?? record.id}`}
              >
                Details
              </Link>
              <button className="btn btn--quiet btn--remove" onClick={() => remove.mutate(record.id)}>Remove</button>
            </div>
            <button
              className="btn wishlist__move"
              onClick={() => move.mutate(record.id)}
            >
              <span aria-hidden="true">+</span>
              Add to Collection
            </button>
          </div>
        )}
      />
    </>
  );
}
