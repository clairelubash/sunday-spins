# Sunday Spins 



A simple Python application for managing a personal vinyl collection. It leverages the [Discogs API](https://www.discogs.com/developers?utm_source=chatgpt.com#page:home) to search for vinyl releases, retrieve release information, and update the personal collection. 

## Quickstart
1. Clone the repository

```
git clone <repository-url>
cd sunday-spins
```

2. Create and activate a virtual environment

```
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies

```
pip install -r requirements.txt
```

4. Configure environment variables by creating an .env file in the project root:

```
DISCOGS_CONSUMER_KEY=your_key
DISCOGS_CONSUMER_SECRET=your_secret
```
>[!NOTE]  
> Discogs will provide the consumer key and secret for free after you've [registered an application](https://www.discogs.com/settings/developers). 


5. Start the API

```
uvicorn app.main:app --reload
```

Interactive API documentation is available at http://127.0.0.1:8000/docs.

6. Start the UI in a separate terminal

```
cd frontend
npm install
npm run dev
```

Open the UI at http://localhost:5173.

## API Endpoints

| Endpoint                             | Description |
| ------------------------------------ | ---------------------------------- |
| `GET /discogs/search`                | Search Discogs for vinyl releases  |
| `GET /discogs/releases/{release_id}` | Retrieve Discogs release details   |
| `GET /collection/`                   | Retrieve the collection            |
| `GET /collection/?q={query}`         | Search the collection              |
| `GET /collection/{item_id}`          | Retrieve a collection item         |
| `POST /collection/`                  | Add a release to the collection    |
| `DELETE /collection/{item_id}`       | Remove an item from the collection | 
| `GET /wishlist/`                     | Retrieve the wishlist              |
| `POST /wishlist/`                    | Add a release to the wishlist      |
| `DELETE /wishlist/{item_id}`          | Remove an item from the wishlist   |
| `POST /wishlist/{item_id}/move-to-collection` | Move a wishlist item to the collection |
| `GET /spins/today?spin_date={date}` | Retrieve the selected spin for a date |
| `POST /spins/` | Add a collection record to a day's spins |
| `GET /spins/top?limit={count}` | Retrieve the most-spun records |


