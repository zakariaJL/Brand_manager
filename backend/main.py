"""
Brand Manager API — Personal brand content management system.
FastAPI backend powering ideation, scripting, video repurposing, and content scheduling.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.models.database import init_db
from app.routers import ideas, repurpose, scripts, trending, brand_voice

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: initialize database
    await init_db()
    print("✓ Database initialized")
    yield
    # Shutdown
    print("✓ Shutting down")


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered personal brand content manager. Ideation → Scripting → Scheduling → Posting.",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS — allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(ideas.router, prefix=settings.API_PREFIX)
app.include_router(repurpose.router, prefix=settings.API_PREFIX)
app.include_router(scripts.router, prefix=settings.API_PREFIX)
app.include_router(trending.router, prefix=settings.API_PREFIX)
app.include_router(brand_voice.router, prefix=settings.API_PREFIX)


@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": "0.1.0",
        "status": "running",
        "docs": "/docs",
        "endpoints": {
            "ideas": f"{settings.API_PREFIX}/ideas",
            "repurpose": f"{settings.API_PREFIX}/repurpose",
            "scripts": f"{settings.API_PREFIX}/scripts",
            "trending": f"{settings.API_PREFIX}/trending",
            "brand_voice": f"{settings.API_PREFIX}/brand-voice",
        },
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
