import { useEffect } from "react";
import { Link, useSearchParams } from "react-router-dom";
import PageHeader from "../../components/PageHeader";
import RecordGrid from "../../components/RecordGrid";
import SearchBox from "../../components/SearchBox";
import { useDiscogsSearch } from "./hooks";
import { DISCOGS_SEARCH_STORAGE_KEY } from "./searchState";

export default function SearchPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const q = searchParams.get("q") ?? "";
  const query = useDiscogsSearch(q);

  useEffect(() => {
    if (q) {
      window.localStorage.setItem(DISCOGS_SEARCH_STORAGE_KEY, q);
    } else {
      const savedQuery = window.localStorage.getItem(DISCOGS_SEARCH_STORAGE_KEY);
      if (savedQuery) {
        setSearchParams({ q: savedQuery }, { replace: true });
      }
    }
  }, [q, setSearchParams]);

  useEffect(() => {
    const syncSearch = (event) => {
      if (event.key !== DISCOGS_SEARCH_STORAGE_KEY) return;
      setSearchParams(event.newValue ? { q: event.newValue } : {}, { replace: true });
    };

    window.addEventListener("storage", syncSearch);
    return () => window.removeEventListener("storage", syncSearch);
  }, [setSearchParams]);

  return (
    <section className="search-page">
      <PageHeader title="Search for Records" />
      <div className="search-page__form">
        <SearchBox
          label="Search Discogs"
          placeholder="Search album or artist..."
          persistKey={DISCOGS_SEARCH_STORAGE_KEY}
        />
      </div>
      {q ? (
        <RecordGrid
          query={query}
          emptyMessage={`No vinyl releases found for “${q}”.`}
          linkState={{ source: "search" }}
          renderActions={(record) => (
            <Link
              className="btn record__details"
              to={`/releases/${record.id}`}
              state={{ source: "search" }}
            >
              Details
            </Link>
          )}
        />
      ) : (
        <p className="status"></p>
      )
      }
    </section>
  );
}
