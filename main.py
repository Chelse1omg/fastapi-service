import os

import redis
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")
cache = redis.from_url(REDIS_URL) if REDIS_URL else None

app = FastAPI(title="Mini service")


@app.get("/")
def root():
    visits = None
    if cache is not None:
        try:
            visits = cache.incr("visits")
        except redis.RedisError:
            visits = None
    return {"message": "Hello from FastAPI", "visits": visits}


@app.get("/health")
def health():
    return {"status": "ok"}
