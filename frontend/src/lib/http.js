const BASE = import.meta.env.VITE_API_URL ?? "/api";

/** Thin fetch wrapper: JSON in/out, query params, FastAPI `detail` errors. */
export async function http(path, { method = "GET", params, body } = {}) {
  const url = new URL(BASE + path, window.location.origin);
  Object.entries(params ?? {}).forEach(([k, v]) => v && url.searchParams.set(k, v));

  const res = await fetch(url, {
    method,
    headers: body ? { "Content-Type": "application/json" } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!res.ok) {
    const { detail } = await res.json().catch(() => ({}));
    throw new Error(typeof detail === "string" ? detail : `Request failed (${res.status})`);
  }
  return res.status === 204 ? null : res.json();
}
