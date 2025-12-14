from fastapi import FastAPI

app = FastAPI(
    title="Real-Time Quality Dashboard API",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "quality-dashboard-api",
        "version": "0.1.0",
    }
