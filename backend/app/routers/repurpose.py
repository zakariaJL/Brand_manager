"""
Repurpose Router — Paste a video link, get YOUR version of the content.
Extracts ideas from any video and rewrites them in your brand voice.
"""

import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models import get_db, VideoRepurpose, Idea, BrandVoice, ContentStatus
from app.schemas.content import VideoRepurposeRequest, VideoRepurposeResponse
from app.services.video_service import video_service
from app.services.gemini_service import gemini_service

router = APIRouter(prefix="/repurpose", tags=["repurpose"])


@router.post("/", response_model=VideoRepurposeResponse)
async def repurpose_video(req: VideoRepurposeRequest, db: AsyncSession = Depends(get_db)):
    """
    Paste a video URL → get transcript → extract ideas → rewrite in YOUR voice.

    Supports: YouTube, TikTok, Instagram Reels, Twitter/X videos.
    """
    # Step 1: Extract transcript
    video_data = await video_service.extract_transcript(req.url)

    if not video_data.get("transcript"):
        raise HTTPException(
            status_code=422,
            detail=f"Could not extract transcript from {req.url}. "
                   f"Error: {video_data.get('error', 'No subtitles/transcript available')}"
        )

    # Step 2: Get brand voice
    voice_result = await db.execute(
        select(BrandVoice).where(BrandVoice.is_active == True)
    )
    voice = voice_result.scalar_one_or_none()
    voice_dict = {
        "tone_description": voice.tone_description if voice else "motivational, science-backed, direct",
        "content_pillars": voice.content_pillars if voice else ["discipline", "psychology", "business"],
        "target_audience": voice.target_audience if voice else "young adults seeking self-improvement",
    }

    # Step 3: AI repurpose — extract ideas and rewrite in your voice
    try:
        repurposed_raw = await gemini_service.repurpose_video(
            transcript=video_data["transcript"],
            source_title=video_data.get("title", "Unknown"),
            brand_voice=voice_dict,
        )
        repurposed = json.loads(repurposed_raw)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI repurpose failed: {str(e)}")

    # Step 4: Save to database
    db_repurpose = VideoRepurpose(
        source_url=req.url,
        source_title=video_data.get("title"),
        source_channel=video_data.get("channel"),
        transcript=video_data["transcript"][:10000],  # Cap storage
        key_ideas=repurposed.get("key_ideas_extracted", []),
    )

    # Step 5: Auto-create ideas from repurposed concepts
    idea_id = None
    if req.auto_generate_scripts:
        for concept in repurposed.get("repurposed_concepts", []):
            new_idea = Idea(
                raw_text=concept.get("your_angle", ""),
                expanded_concept=json.dumps(concept),
                source="video",
                status=ContentStatus.RESEARCHING,
                tags=["repurposed", video_data.get("channel", "")],
            )
            db.add(new_idea)
            await db.flush()
            if idea_id is None:
                idea_id = new_idea.id

    db_repurpose.idea_id = idea_id
    db.add(db_repurpose)
    await db.commit()
    await db.refresh(db_repurpose)

    return VideoRepurposeResponse(
        id=db_repurpose.id,
        source_url=db_repurpose.source_url,
        source_title=db_repurpose.source_title,
        source_channel=db_repurpose.source_channel,
        key_ideas=db_repurpose.key_ideas,
        repurposed_concepts=repurposed.get("repurposed_concepts", []),
        idea_id=db_repurpose.idea_id,
        created_at=db_repurpose.created_at,
    )


@router.get("/", response_model=list[VideoRepurposeResponse])
async def list_repurposes(
    limit: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """List all video repurposes."""
    result = await db.execute(
        select(VideoRepurpose).order_by(VideoRepurpose.created_at.desc()).limit(limit)
    )
    repurposes = result.scalars().all()

    return [
        VideoRepurposeResponse(
            id=r.id,
            source_url=r.source_url,
            source_title=r.source_title,
            source_channel=r.source_channel,
            key_ideas=r.key_ideas or [],
            idea_id=r.idea_id,
            created_at=r.created_at,
        )
        for r in repurposes
    ]
