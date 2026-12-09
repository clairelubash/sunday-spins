import { useQuery } from "@tanstack/react-query";
import { useInvalidatingMutation } from "../../lib/useInvalidatingMutation";
import * as api from "./api";

export const useCollection = (q = "") => useQuery({ queryKey: ["collection", q], queryFn: () => api.listCollection(q) });
export const useAddToCollection = () => useInvalidatingMutation(api.addToCollection, ["collection"]);
export const useRemoveFromCollection = () => useInvalidatingMutation(api.removeFromCollection, ["collection"]);
