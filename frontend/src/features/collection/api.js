import { http } from "../../lib/http";

export const listCollection = (q) => http("/collection/", { params: { q } });
export const addToCollection = (releaseId) => http("/collection/", { method: "POST", body: { discogs_release_id: releaseId } });
export const removeFromCollection = (itemId) => http(`/collection/${itemId}`, { method: "DELETE" });
