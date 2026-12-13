import { useState } from "react";
import PageHeader from "../../components/PageHeader";
import QueryBoundary from "../../components/QueryBoundary";
import RecordCard from "../../components/RecordCard";
import { useCollection } from "../collection/hooks";
import { useAddTodaySpin, useTodaySpin, useTopSpins } from "./hooks";

function getLocalDate() {
  const now = new Date();
  const offset = now.getTimezoneOffset() * 60_000;
  return new Date(now.getTime() - offset).toISOString().slice(0, 10);
}

function TopSpins({ query }) {
  return (
    <QueryBoundary query={query}>
      {(records) =>
        records.length ? (
          <ol className="top-spins">
            {records.map((record, index) => (
              <li className="top-spins__item" key={record.discogs_release_id}>
                <span className="top-spins__rank">{index + 1}</span>
                {record.cover_image && <img src={record.cover_image} alt="" loading="lazy" />}
                <span className="top-spins__record">
                  <strong>{record.title}</strong>
                  <span>{record.artist}</span>
                </span>
                <span className="top-spins__count">
                  {record.spin_count} {record.spin_count === 1 ? "spin" : "spins"}
                </span>
              </li>
            ))}
          </ol>
        ) : (
          <p className="status">Your top spins will show up here after you add a record.</p>
        )
      }
    </QueryBoundary>
  );
}

export default function SpinsPage() {
  const [spinDate] = useState(getLocalDate);
  const [search, setSearch] = useState("");
  const [candidate, setCandidate] = useState(null);
  const collectionQuery = useCollection("");
  const todayQuery = useTodaySpin(spinDate);
  const topQuery = useTopSpins();
  const addSpin = useAddTodaySpin();
  const normalizedSearch = search.trim().toLocaleLowerCase();

  const randomize = () => {
    const records = collectionQuery.data ?? [];
    if (!records.length) return;
    const choices =
      records.length > 1 && candidate
        ? records.filter((record) => record.id !== candidate.id)
        : records;
    setCandidate(choices[Math.floor(Math.random() * choices.length)]);
  };

  const chooseSpin = () => {
    if (!candidate) return;
    addSpin.mutate({ collectionItemId: candidate.id, spinDate });
  };

  return (
    <>
      <PageHeader title="My Spins" />
      <div className="spins-page">
        <section className="spins-section" aria-labelledby="today-spin-heading">
          <div className="spins-section__header">
            <div>
              <p className="eyebrow">On the turntable</p>
              <h2 id="today-spin-heading">Today’s Spin</h2>
            </div>
            <time dateTime={spinDate}>
              {new Date(`${spinDate}T12:00:00`).toLocaleDateString(undefined, {
                weekday: "long",
                month: "long",
                day: "numeric",
              })}
            </time>
          </div>

          <QueryBoundary query={todayQuery}>
            {(todaySpin) =>
              todaySpin ? (
                <div className="today-spin">
                  <RecordCard record={todaySpin} />
                </div>
              ) : (
                <p className="status">Choose a record from your collection to start today’s spin.</p>
              )
            }
          </QueryBoundary>

          <div className="spin-picker">
            <div className="spin-picker__controls">
              <label className="spin-picker__search">
                <span>Find a record in My Collection</span>
                <input
                  type="search"
                  value={search}
                  onChange={(event) => setSearch(event.target.value)}
                  placeholder="Search artist or album"
                />
              </label>
              <button
                className="btn btn--quiet"
                type="button"
                onClick={randomize}
                disabled={!collectionQuery.data?.length}
              >
                Randomize
              </button>
            </div>

            <QueryBoundary query={collectionQuery}>
              {(records) => {
                const matches = normalizedSearch
                  ? records.filter((record) =>
                      `${record.title} ${record.artist}`.toLocaleLowerCase().includes(normalizedSearch)
                    )
                  : records;
                return matches.length ? (
                  <ul className="spin-picker__results">
                    {matches.map((record) => (
                      <li key={record.id}>
                        <button
                          className={candidate?.id === record.id ? "spin-picker__record selected" : "spin-picker__record"}
                          type="button"
                          onClick={() => setCandidate(record)}
                          aria-pressed={candidate?.id === record.id}
                        >
                          {record.cover_image ? <img src={record.cover_image} alt="" loading="lazy" /> : <span className="spin-picker__blank" />}
                          <span>
                            <strong>{record.title}</strong>
                            <span>{record.artist}</span>
                          </span>
                        </button>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="status">
                    {records.length
                      ? "No collection records match your search."
                      : "Your collection is empty. Add records from Search for Records first."}
                  </p>
                );
              }}
            </QueryBoundary>

            {candidate && (
              <div className="spin-picker__confirm">
                <span>
                  Selected: <strong>{candidate.title}</strong> by {candidate.artist}
                </span>
                <button className="btn" type="button" onClick={chooseSpin} disabled={addSpin.isPending}>
                  {addSpin.isPending ? "Adding…" : "Set as Today’s Spin"}
                </button>
              </div>
            )}
            {addSpin.error && <p className="field-error" role="alert">{addSpin.error.message}</p>}
          </div>
        </section>

        <section className="spins-section" aria-labelledby="top-spins-heading">
          <div className="spins-section__header">
            <div>
              <p className="eyebrow">Listening history</p>
              <h2 id="top-spins-heading">Top Spins</h2>
            </div>
          </div>
          <TopSpins query={topQuery} />
        </section>
      </div>
    </>
  );
}
