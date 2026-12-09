import requests
from datetime import datetime

from app.utils import normalize_artist_name
from app.settings import settings


class DiscogsService:

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Sunday Spins/1.0"
        })
        self.auth_params = {
            "key": settings.discogs_consumer_key.get_secret_value(),
            "secret": settings.discogs_consumer_secret.get_secret_value()
        }
        self.base_url = settings.base_url

    def search_releases(self, query: str, page=1):
        """
        Search Discogs for vinyl releases based on a query string.
        """
        url = f"{self.base_url}/database/search"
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
        return self._normalize_search_results(response.json())

    @staticmethod
    def _normalize_search_results(data: dict) -> dict:
        for result in data.get("results", []):
            title = result.get("title", "")
            if not isinstance(title, str):
                continue
            artist, separator, release_title = title.partition(" - ")
            if separator:
                result["title"] = (
                    f"{normalize_artist_name(artist)} - {release_title}"
                )
        return data

    def get_top_releases(self, page=1):
        """
        Get the top 10 unique vinyl releases for the current year from Discogs.
        """
        url = f"{self.base_url}/database/search"
        params = {
            **self.auth_params,
            "type": "release",
            "format": "vinyl",
            "year": datetime.now().year,
            "sort": "hot",
            "sort_order": "asc",
            "page": page,
            "per_page": 50
        }

        unique_releases = []
        seen_titles = set()

        while len(unique_releases) < 10:
            response = self.session.get(url, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()

            for release in data.get("results", []):
                title = release.get("title", "").strip().lower()

                if title and title not in seen_titles:
                    seen_titles.add(title)
                    unique_releases.append(release)

                if len(unique_releases) == 10:
                    break

            if not data.get("results"):
                break

            params["page"] += 1

        data["results"] = unique_releases
        data["pagination"]["items"] = len(unique_releases)

        return self._normalize_search_results(data)

    def get_release(self, release_id: int):
        """
        Retrieve complete release details from Discogs by release ID.
        """
        url = f"{self.base_url}/releases/{release_id}"
        response = self.session.get(
            url, 
            params=self.auth_params,
            timeout=15
        )
        response.raise_for_status()
        data = response.json()
        for artist in data.get("artists") or []:
            name = artist.get("name")
            if isinstance(name, str):
                artist["name"] = normalize_artist_name(name)
        return data

    @staticmethod
    def normalize_release(data: dict) -> dict: 
        """
        Normalize release data for consistent representation.
        """
        artists = data.get("artists") or []

        artist_name = ", ".join(
            normalize_artist_name(artist.get("name", ""))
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

        images = data.get("images") or []
        cover = next(
            (
                image
                for image in images
                if image.get("type") == "primary"
                and (image.get("uri") or image.get("uri150"))
            ),
            None
        )
        if cover is None:
            cover = next(
                (
                    image
                    for image in images
                    if image.get("uri") or image.get("uri150")
                ),
                None
            )

        cover_image = (
            (cover.get("uri") or cover.get("uri150"))
            if cover
            else data.get("cover_image")
        )

        return {
            "discogs_release_id": data["id"],
            "title": data["title"],
            "artist": artist_name or "Unknown Artist",
            "year": year,
            "label": label_name or None,
            "catalog_number": catalog_numbers or None,
            "country": data.get("country"),
            "format": ", ".join(format_names) or None,
            "cover_image": cover_image or None,
            "genres": data.get("genres") or []
        }

