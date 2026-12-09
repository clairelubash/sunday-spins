import re


def normalize_artist_name(name: str) -> str:
    return re.sub(r"\s+\(\d+\)$", "", name.strip())
