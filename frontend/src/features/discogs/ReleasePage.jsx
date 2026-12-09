import { useLocation, useParams } from "react-router-dom";
import QueryBoundary from "../../components/QueryBoundary";
import AddToLists from "./AddToLists";
import { useRelease } from "./hooks";

export default function ReleasePage() {
  const query = useRelease(useParams().releaseId);
  const showAddButtons = useLocation().state?.source === "search";

  return (
    <QueryBoundary query={query}>
      {(release) => (
        <article className="release">
          {release.cover_image && <img className="release__cover" src={release.cover_image} alt={`Cover of ${release.title}`} />}
          <div>
            <h1>{release.title}</h1>
            <p className="release__meta">
              {[release.artist, release.year].filter(Boolean).join(", ")}
            </p>
            {showAddButtons && (
              <AddToLists releaseId={release.id} />
            )}
            {(release.label || release.country || release.genres?.length > 0) && (
              <div className="release__taxonomy">
                {release.label && <p><strong>Label:</strong> {release.label}</p>}
                {release.country && <p><strong>Country:</strong> {release.country}</p>}
                {release.genres?.length > 0 && (
                  <p><strong>Genres:</strong> {release.genres.join(", ")}</p>
                )}
              </div>
            )}
            {release.tracklist?.length > 0 && (
              <ol className="tracklist">
                {release.tracklist.map((t) => (
                  <li key={`${t.position}-${t.title}`}>
                    <span>{t.position}</span>
                    <span>{t.title}</span>
                    <span>{t.duration}</span>
                  </li>
                ))}
              </ol>
            )}
            {release.credits?.length > 0 && (
              <details className="release__extras">
                <summary>Credits</summary>
                <ul className="release__credits">
                  {release.credits.map((credit, index) => (
                    <li key={`${credit.id ?? credit.name}-${credit.role ?? ""}-${index}`}>
                      {credit.name}
                      {credit.role && ` — ${credit.role}`}
                    </li>
                  ))}
                </ul>
              </details>
            )}
          </div>
        </article>
      )}
    </QueryBoundary>
  );
}
