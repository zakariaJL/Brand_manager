"""
Brand Voice Router — Configure and manage your personal brand voice profile.
This is what makes AI outputs sound like YOU.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models import get_db, BrandVoice
from app.schemas.content import BrandVoiceUpdate

router = APIRouter(prefix="/brand-voice", tags=["brand-voice"])


@router.get("/")
async def get_brand_voice(db: AsyncSession = Depends(get_db)):
    """Get the active brand voice profile."""
    result = await db.execute(
        select(BrandVoice).where(BrandVoice.is_active == True)
    )
    voice = result.scalar_one_or_none()

    if not voice:
        # Create default
        voice = BrandVoice(
            name="default",
            tone_description="Motivational, science-backed, direct. Like a smart friend giving you the truth.",
            vocabulary_notes="Simple, powerful words. No corporate jargon. Use 'you' a lot. Short sentences for impact.",
            target_audience="Young adults (18-35) who want to improve themselves but are tired of generic advice. They want science and real talk.",
            content_pillars=["discipline", "psychology", "science-backed habits", "entrepreneurship", "build in public"],
            hooks_style="Start with a surprising fact, a bold claim, or a question that challenges common thinking. E.g.: 'Scientists found that discipline has nothing to do with willpower...'",
            cta_style="Direct but conversational. 'Follow for more science-backed strategies' or 'Save this for when you need it'",
            example_scripts=[],
            is_active=True,
        )
        db.add(voice)
        await db.commit()
        await db.refresh(voice)

    return voice


@router.put("/")
async def update_brand_voice(
    updates: BrandVoiceUpdate,
    db: AsyncSession = Depends(get_db),
):
    """Update your brand voice profile."""
    result = await db.execute(
        select(BrandVoice).where(BrandVoice.is_active == True)
    )
    voice = result.scalar_one_or_none()

    if not voice:
        voice = BrandVoice(is_active=True)
        db.add(voice)

    for key, value in updates.model_dump(exclude_unset=True).items():
        if value is not None:
            setattr(voice, key, value)

    await db.commit()
    await db.refresh(voice)
    return voice
