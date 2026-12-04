import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Discogs API configuration
CONSUMER_KEY = os.getenv("DISCOGS_CONSUMER_KEY")
CONSUMER_SECRET = os.getenv("DISCOGS_CONSUMER_SECRET")

BASE_URL = "https://api.discogs.com"


class DiscogsService:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Sunday Spins/1.0"
        })
        self.auth_params = {
            "key": CONSUMER_KEY,
            "secret": CONSUMER_SECRET
        }

    def search_releases(self, query: str, page=1):
        url = f"{BASE_URL}/database/search"
        params = {
            **self.auth_params,
            "q": query,
            "type": "release",
            "format": "vinyl",
            "page": page,
            "per_page": 20
        }
        response = self.session.get(
            url, 
            params=params,
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    def get_release(self, release_id: int):
        url = f"{BASE_URL}/releases/{release_id}"
        response = self.session.get(
            url, 
            params=self.auth_params,
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    @staticmethod
    def normalize_release(data: dict) -> dict: 
        artists = data.get("artists", [])

        artist_name = ", ".join(
            artist.get("name", "")
            for artist in artists
            if artist.get("name")
        )

        labels = data.get("labels", [])

        label_name = ", ".join(
            label.get("name", "")
            for label in labels
            if label.get("name")
        )

        catalog_numbers = ", ".join(
            label.get("catno", "")
            for label in labels
            if label.get("catno")
        )

        formats = data.get("formats", [])

        format_names = []

        for fmt in formats:
            name = fmt.get("name")

            if name:
                format_names.append(name)

        release_date = data.get("released", "")

        year = data.get("year")

        if not year and release_date:
            try:
                year = int(release_date[:4])
            except (ValueError, TypeError):
                year = None

        return {
            "discogs_release_id": data["id"],
            "title": data["title"],
            "artist": artist_name or "Unknown Artist",
            "year": year,
            "label": label_name or None,
            "catalog_number": catalog_numbers or None,
            "country": data.get("country"),
            "format": ", ".join(format_names) or None
        }

