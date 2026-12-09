import { useQuery } from "@tanstack/react-query";
import * as api from "./api";

export const useDiscogsSearch = (q) => useQuery({ queryKey: ["discogs", "search", q], queryFn: () => api.searchReleases(q), enabled: !!q });
export const useRelease = (releaseId) => useQuery({ queryKey: ["discogs", "release", releaseId], queryFn: () => api.getRelease(releaseId) });
