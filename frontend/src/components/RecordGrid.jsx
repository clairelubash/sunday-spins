import QueryBoundary from "./QueryBoundary";
import RecordCard from "./RecordCard";

function sortRecords(records, sortBy) {
  return [...records].sort((a, b) => {
    if (sortBy === "date_added") {
      return Date.parse(b.date_added) - Date.parse(a.date_added);
    }

    return String(a[sortBy] ?? "").localeCompare(
      String(b[sortBy] ?? ""),
      undefined,
      { numeric: true, sensitivity: "base" }
    );
  });
}

export default function RecordGrid({ query, emptyMessage, renderActions, linkState, sortBy }) {
  return (
    <QueryBoundary query={query}>
      {(records) =>
        records.length ? (
          <ul className="grid">
            {(sortBy ? sortRecords(records, sortBy) : records).map((record) => (
              <li key={record.id}>
                <RecordCard record={record} linkState={linkState}>
                  {renderActions?.(record)}
                </RecordCard>
              </li>
            ))}
          </ul>
        ) : (
          <p className="status">{emptyMessage}</p>
        )
      }
    </QueryBoundary>
  );
}
