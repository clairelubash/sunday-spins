import { Link } from "react-router-dom";

export default function RecordCard({ record, children, linkState }) {
  const releaseId = record.discogs_release_id ?? record.id;
  return (
    <article className="record">
      <Link
        className="record__sleeve"
        to={`/releases/${releaseId}`}
        state={linkState}
        aria-label={[record.title, record.artist].filter(Boolean).join(" by ")}
      >
        {record.cover_image ? <img src={record.cover_image} alt="" loading="lazy" /> : <span className="record__blank" />}
      </Link>
      <h3 className="record__title">{record.title}</h3>
      <p className="record__meta">{[record.artist, record.year].filter(Boolean).join(", ")}</p>
      {children && <div className="actions">{children}</div>}
    </article>
  );
}