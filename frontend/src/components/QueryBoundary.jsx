/** Renders loading and error states for a React Query result, then `children(data)`. */
export default function QueryBoundary({ query, children }) {
  if (query.isPending) return <p className="status">Loading…</p>;
  if (query.error) return <p className="status status--error" role="alert">{query.error.message}</p>;
  return children(query.data);
}
