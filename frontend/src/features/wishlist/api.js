import { http } from "../../lib/http";

export const listWishlist = () => http("/wishlist/");
export const addToWishlist = (releaseId) => http("/wishlist/", { method: "POST", body: { discogs_release_id: releaseId } });
export const removeFromWishlist = (itemId) => http(`/wishlist/${itemId}`, { method: "DELETE" });
export const moveToCollection = (itemId) => http(`/wishlist/${itemId}/move-to-collection`, { method: "POST" });
