const top = (values, n = 1) => {
  const counts = new Map();
  values.filter(Boolean).forEach((v) => counts.set(v, (counts.get(v) ?? 0) + 1));
  return [...counts].sort((a, b) => b[1] - a[1]).slice(0, n);
};

export const getStats = (items) => ({
  total: items.length,
  genres: top(items.flatMap((i) => i.genres ?? []), 3),
  decade: top(items.map((i) => i.year && `${Math.floor(i.year / 10) * 10}s`))[0],
  artist: top(items.map((i) => i.artist))[0],
});