"""
Ideas Router — Quick capture and AI expansion of raw ideas.
The "Idea Spark" feature: drop a sentence, get a full content concept.
"""

import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models import get_db, Idea, Script, BrandVoice, ContentStatus
from app.schemas.content import IdeaCreate, IdeaResponse
from app.services.gemini_service import gemini_service

router = APIRouter(prefix="/ideas", tags=["ideas"])


@router.post("/", response_model=IdeaResponse)
async def create_idea(idea: IdeaCreate, db: AsyncSession = Depends(get_db)):
    """
    Capture a raw idea — even a single sentence.
    If auto_expand is True, Gemini will expand it into a full concept.
    """
    db_idea = Idea(
        raw_text=idea.raw_text,
        category=idea.category,
        tags=idea.tags,
        source=idea.source,
    )

    if idea.auto_expand:
        # Get brand voice
        voice_result = await db.execute(
            select(BrandVoice).where(BrandVoice.is_active == True)
        )
        voice = voice_result.scalar_one_or_none()
        voice_dict = {
            "tone_description": voice.tone_description if voice else "motivational, science-backed, direct",
            "target_audience": voice.target_audience if voice else "young adults seeking self-improvement",
            "content_pillars": voice.content_pillars if voice else ["discipline", "psychology", "business"],
        }

        try:
            expanded = await gemini_service.expand_idea(idea.raw_text, voice_dict)
            expanded_data = json.loads(expanded)
            db_idea.expanded_concept = expanded_data.get("expanded_concept", "")
            db_idea.category = expanded_data.get("category", idea.category)
            db_idea.tags = expanded_data.get("tags", idea.tags)
            db_idea.status = ContentStatus.RESEARCHING
        except Exception as e:
            # Still save the idea even if AI fails
            db_idea.expanded_concept = f"[AI expansion failed: {str(e)}]"

    db.add(db_idea)
    await db.commit()
    await db.refresh(db_idea)

    return IdeaResponse(
        id=db_idea.id,
        raw_text=db_idea.raw_text,
        expanded_concept=db_idea.expanded_concept,
        category=db_idea.category,
        tags=db_idea.tags or [],
        source=db_idea.source,
        status=db_idea.status,
        priority=db_idea.priority,
        created_at=db_idea.created_at,
        scripts_count=0,
    )


@router.get("/", response_model=list[IdeaResponse])
async def list_ideas(
    status: str = None,
    category: str = None,
    limit: int = 50,
    offset: int = 0,
    db: AsyncSession = Depends(get_db),
):
    """List all ideas with optional filtering."""
    query = select(Idea).order_by(Idea.created_at.desc())

    if status:
        query = query.where(Idea.status == status)
    if category:
        query = query.where(Idea.category == category)

    query = query.offset(offset).limit(limit)
    result = await db.execute(query)
    ideas = result.scalars().all()

    responses = []
    for idea in ideas:
        # Count scripts
        count_result = await db.execute(
            select(func.count(Script.id)).where(Script.idea_id == idea.id)
        )
        scripts_count = count_result.scalar() or 0

        responses.append(IdeaResponse(
            id=idea.id,
            raw_text=idea.raw_text,
            expanded_concept=idea.expanded_concept,
            category=idea.category,
            tags=idea.tags or [],
            source=idea.source,
            status=idea.status,
            priority=idea.priority,
            created_at=idea.created_at,
            scripts_count=scripts_count,
        ))

    return responses


@router.post("/{idea_id}/generate-scripts")
async def generate_scripts_from_idea(
    idea_id: int,
    platforms: list[str] = ["instagram", "tiktok", "linkedin"],
    db: AsyncSession = Depends(get_db),
):
    """Generate platform-specific scripts from an idea."""
    result = await db.execute(select(Idea).where(Idea.id == idea_id))
    idea = result.scalar_one_or_none()
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")

    # Get brand voice
    voice_result = await db.execute(
        select(BrandVoice).where(BrandVoice.is_active == True)
    )
    voice = voice_result.scalar_one_or_none()
    voice_dict = {
        "tone_description": voice.tone_description if voice else "motivational, science-backed, direct",
        "hooks_style": voice.hooks_style if voice else "Start with a provocative question or surprising fact",
        "cta_style": voice.cta_style if voice else "Direct but not pushy",
        "vocabulary_notes": voice.vocabulary_notes if voice else "Simple, powerful words",
        "content_pillars": voice.content_pillars if voice else ["discipline", "psychology", "business"],
        "target_audience": voice.target_audience if voice else "young adults seeking self-improvement",
    }

    concept = idea.expanded_concept or idea.raw_text
    scripts = []

    for platform in platforms:
        try:
            script_data = await gemini_service.generate_script(concept, platform, voice_dict)
            parsed = json.loads(script_data)

            db_script = Script(
                idea_id=idea.id,
                platform=platform,
                title=parsed.get("title"),
                hook=parsed.get("hook"),
                body=parsed.get("body"),
                cta=parsed.get("cta"),
                caption=parsed.get("caption"),
                hashtags=parsed.get("hashtags", []),
                estimated_duration=parsed.get("estimated_duration_seconds"),
                status=ContentStatus.SCRIPTED,
            )
            db.add(db_script)
            scripts.append(parsed)
        except Exception as e:
            scripts.append({"platform": platform, "error": str(e)})

    idea.status = ContentStatus.SCRIPTED
    await db.commit()

    return {"idea_id": idea_id, "scripts_generated": len(scripts), "scripts": scripts}
