import { useSearchParams } from "react-router-dom";

/** Submits to the `?q=` URL param, so searches are linkable and survive refresh. */
export default function SearchBox({ label, placeholder, persistKey }) {
  const [params, setParams] = useSearchParams();
  const q = params.get("q") ?? "";

  const submit = (e) => {
    e.preventDefault();
    const value = new FormData(e.currentTarget).get("q").trim();
    if (persistKey) {
      if (value) {
        window.localStorage.setItem(persistKey, value);
      } else {
        window.localStorage.removeItem(persistKey);
      }
    }
    setParams(value ? { q: value } : {});
  };

  const clearIfEmpty = (e) => {
    if (persistKey && !e.currentTarget.value) {
      window.localStorage.removeItem(persistKey);
      setParams({});
    }
  };

  return (
    <form className="searchbox" role="search" onSubmit={submit}>
      <input key={q} name="q" type="search" defaultValue={q} onChange={clearIfEmpty} aria-label={label} placeholder={placeholder} />
      <button className="btn" type="submit">Search</button>
    </form>
  );
}
