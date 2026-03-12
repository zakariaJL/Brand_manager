"""
Trending Router — Discover trending topics in your niche.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import get_db
from app.services.scraper_service import scraper_service

router = APIRouter(prefix="/trending", tags=["trending"])


@router.get("/")
async def get_trending(db: AsyncSession = Depends(get_db)):
    """Get trending topics from all sources."""
    return await scraper_service.get_all_trending()


@router.get("/search")
async def search_topics(query: str):
    """Search for content ideas around a specific topic."""
    return await scraper_service.search_topic(query)
