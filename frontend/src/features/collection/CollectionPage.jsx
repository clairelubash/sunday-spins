import { useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import PageHeader from "../../components/PageHeader";
import RecordGrid from "../../components/RecordGrid";
import RecordSort from "../../components/RecordSort";
import CollectionStats from "./CollectionStats";
import { useCollection, useRemoveFromCollection } from "./hooks";

export default function CollectionPage() {
  const q = useSearchParams()[0].get("q") ?? "";
  const [sortBy, setSortBy] = useState("artist");
  const query = useCollection(q);
  const remove = useRemoveFromCollection();

  return (
    <>
      <PageHeader title="My Collection">
        <RecordSort value={sortBy} onChange={setSortBy} />
      </PageHeader>
      {!q && <CollectionStats />}
      <RecordGrid
        query={query}
        emptyMessage={q ? `No records match “${q}”.` : "Your collection is empty. Use Search for Records to add one."}
        sortBy={sortBy}
        renderActions={(record) => (
          <>
            <Link
              className="btn record__details"
              to={`/releases/${record.discogs_release_id ?? record.id}`}
            >
              Details
            </Link>
            <button className="btn btn--quiet btn--remove" onClick={() => remove.mutate(record.id)}>Remove</button>
          </>
        )}
      />
    </>
  );
}
