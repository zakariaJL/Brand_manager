"""
Scripts Router — Manage generated scripts, edit, schedule, and track.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models import get_db, Script, ContentStatus

router = APIRouter(prefix="/scripts", tags=["scripts"])


@router.get("/")
async def list_scripts(
    status: str = None,
    platform: str = None,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
):
    """List all scripts with optional filtering."""
    query = select(Script).order_by(Script.created_at.desc())

    if status:
        query = query.where(Script.status == status)
    if platform:
        query = query.where(Script.platform == platform)

    result = await db.execute(query.limit(limit))
    return result.scalars().all()


@router.get("/{script_id}")
async def get_script(script_id: int, db: AsyncSession = Depends(get_db)):
    """Get a single script with full details."""
    result = await db.execute(select(Script).where(Script.id == script_id))
    script = result.scalar_one_or_none()
    if not script:
        raise HTTPException(status_code=404, detail="Script not found")
    return script


@router.patch("/{script_id}")
async def update_script(
    script_id: int,
    updates: dict,
    db: AsyncSession = Depends(get_db),
):
    """Update a script (edit hook, body, caption, status, etc.)."""
    result = await db.execute(select(Script).where(Script.id == script_id))
    script = result.scalar_one_or_none()
    if not script:
        raise HTTPException(status_code=404, detail="Script not found")

    allowed_fields = [
        "title", "hook", "body", "cta", "caption",
        "hashtags", "status", "scheduled_for", "notes",
    ]

    for key, value in updates.items():
        if key in allowed_fields:
            setattr(script, key, value)

    await db.commit()
    await db.refresh(script)
    return script


@router.post("/{script_id}/schedule")
async def schedule_script(
    script_id: int,
    scheduled_for: str,
    db: AsyncSession = Depends(get_db),
):
    """Schedule a script for posting."""
    from datetime import datetime

    result = await db.execute(select(Script).where(Script.id == script_id))
    script = result.scalar_one_or_none()
    if not script:
        raise HTTPException(status_code=404, detail="Script not found")

    script.scheduled_for = datetime.fromisoformat(scheduled_for)
    script.status = ContentStatus.SCHEDULED
    await db.commit()

    return {"message": "Script scheduled", "scheduled_for": script.scheduled_for}
