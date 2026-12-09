import { useQuery } from "@tanstack/react-query";
import { useInvalidatingMutation } from "../../lib/useInvalidatingMutation";
import * as api from "./api";

export const useWishlist = () => useQuery({ queryKey: ["wishlist"], queryFn: api.listWishlist });
export const useAddToWishlist = () => useInvalidatingMutation(api.addToWishlist, ["wishlist"]);
export const useRemoveFromWishlist = () => useInvalidatingMutation(api.removeFromWishlist, ["wishlist"]);
export const useMoveToCollection = () => useInvalidatingMutation(api.moveToCollection, ["wishlist", "collection"]);
