import { useCollection } from "./hooks";
import { getStats } from "./stats";

function Stat({ label, value, note, primary }) {
  return (
    <div className={primary ? "stat" : "stat"}>
      <dt>{label}</dt>
      <dd>
        {value}
        {note && <small>{note}</small>}
      </dd>
    </div>
  );
}

export default function CollectionStats() {
  const { data } = useCollection(""); // shares the cached full list
  if (!data?.length) return null;
  const { total, genres, decade, artist } = getStats(data);

  return (
    <dl className="stats">
      <Stat primary label="Total Records" value={total} />
      {decade && <Stat label="Favorite Decade" value={decade[0]} note={`${decade[1]} records`} />}
      {artist?.[1] > 1 && <Stat label="Most Collected Artist" value={artist[0]} note={`${artist[1]} records`} />}
      {genres.length > 0 && (
        <div className="stat stat--wide">
          <dt>Top Genres</dt>
          <dd>
            <ul className="chips">
              {genres.map(([name, count]) => (
                <li key={name}>{name} <span>{count}</span></li>
              ))}
            </ul>
          </dd>
        </div>
      )}
    </dl>
  );
}