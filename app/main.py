import os
import redis
from fastapi import FastAPI, HTTPException

app = FastAPI(title="DevOps Pulse API")

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

@app.get("/")
def read_root():
    return {"status": "running", "service": "devops-pulse-api"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/visits")
def count_visits():
    try:
        count = r.incr("hits")
        return {"visits": count, "redis_host": REDIS_HOST}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Redis unavailable: {str(e)}")