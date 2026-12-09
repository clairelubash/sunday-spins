import { http } from "../../lib/http";

// Discogs titles look like "Artist - Album"; map results to the shared record shape.
const toRecord = ({ title, cover_image, thumb, ...rest }) => {
  const [artist, ...album] = title.split(" - ");
  return {
    ...rest,
    title: album.length ? album.join(" - ") : title,
    artist: album.length ? artist : "",
    cover_image: cover_image || thumb,
  };
};

const toRelease = (release) => {
  const images = release.images ?? [];
  const cover =
    images.find((image) => image.type === "primary" && (image.uri || image.uri150)) ??
    images.find((image) => image.uri || image.uri150);

  return {
    ...release,
    artist: (release.artists ?? []).map(({ name }) => name).filter(Boolean).join(", "),
    label: (release.labels ?? []).map(({ name }) => name).filter(Boolean).join(", "),
    cover_image: cover?.uri || cover?.uri150 || release.cover_image || null,
    genres: release.genres ?? [],
    styles: release.styles ?? [],
    credits: release.extraartists ?? [],
  };
};

export const searchReleases = (q) =>
  http("/discogs/search", { params: { q } }).then((res) => res.results.map(toRecord));

export const getRelease = (releaseId) =>
  http(`/discogs/releases/${releaseId}`).then(toRelease);