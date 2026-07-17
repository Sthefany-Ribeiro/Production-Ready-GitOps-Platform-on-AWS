from fastapi import FastAPI
from gitops_demo_api.config import settings
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, Response

app_state = {"ready": False}

@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.readiness_delay_seconds > 0:
        await asyncio.sleep(settings.readiness_delay_seconds)
    app_state["ready"] = True
    yield

app = FastAPI(lifespan=lifespan)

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

@app.get("/ready")
async def ready(response: Response):
    if not app_state["ready"]:
        response.status_code = 503
        return {"status": "not_ready"}
    return {"status": "ready"}