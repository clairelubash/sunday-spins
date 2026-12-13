
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.api import collection, discogs, spins, wishlist
from app.database import initialize_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="Sunday Spins API",
    description="API for managing a personal vinyl collection.",
    version="1.0.0",
    lifespan=lifespan,
    telemetry={
        "logs": False
    }
)


app.include_router(discogs.router)
app.include_router(collection.router)
app.include_router(wishlist.router) 
app.include_router(spins.router)


@app.get("/")
def root():
    return {
        "message": "Sunday Spins API is running."
    }
