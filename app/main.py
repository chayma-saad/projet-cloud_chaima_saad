import csv
import os
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

DATA_FILE = Path(os.getenv("DATA_FILE", Path(__file__).parent.parent / "data" / "iris_demo.csv"))


def load_flowers():
    """Lit le CSV une seule fois, au démarrage."""
    with DATA_FILE.open(newline="") as f:
        return [
            {k: v if k == "species" else float(v) for k, v in row.items()}
            for row in csv.DictReader(f)
        ]


FLOWERS = load_flowers()
app = FastAPI(title="API Iris")

# Seules les routes métier sont mesurées (ni /health, ni /metrics).
BUSINESS_ROUTES = {"/flowers", "/stats"}
REQUESTS = Counter("http_requests_total", "Nombre de requêtes", ["route", "status"])
DURATION = Histogram("http_request_duration_seconds", "Durée des requêtes", ["route"])


@app.middleware("http")
async def measure(request: Request, call_next):
    route = request.url.path
    if route not in BUSINESS_ROUTES:
        return await call_next(request)
    start = time.perf_counter()
    status = 500  # valeur gardée si le code plante
    try:
        response = await call_next(request)
        status = response.status_code
        return response
    finally:
        REQUESTS.labels(route=route, status=str(status)).inc()
        DURATION.labels(route=route).observe(time.perf_counter() - start)


def filter_by_species(species: str):
    result = [f for f in FLOWERS if f["species"] == species.lower()]
    if not result:
        raise HTTPException(status_code=404, detail=f"Espèce inconnue : {species}")
    return result


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.get("/flowers")
def flowers(species: str, limit: int = Query(10, ge=1, le=100)):
    rows = filter_by_species(species)
    return {"species": species.lower(), "total": len(rows), "items": rows[:limit]}


@app.get("/stats")
def stats(species: str):
    rows = filter_by_species(species)
    mean = sum(f["petal_length"] for f in rows) / len(rows)
    return {"species": species.lower(), "count": len(rows), "mean_petal_length": round(mean, 2)}
