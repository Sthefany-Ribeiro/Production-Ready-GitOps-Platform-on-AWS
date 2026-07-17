from fastapi import FastAPI
from gitops_demo_api.config import settings

app = FastAPI()

@app.get("/health")
async def health():
    return {"status": "alive"}

@app.get("/version")
async def version():
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
    }
