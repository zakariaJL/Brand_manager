from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# ── Idea Schemas ──────────────────────────────────────────────

class IdeaCreate(BaseModel):
    raw_text: str
    category: Optional[str] = None
    tags: list[str] = []
    source: str = "manual"
    auto_expand: bool = True  # Automatically expand with AI


class IdeaResponse(BaseModel):
    id: int
    raw_text: str
    expanded_concept: Optional[str]
    category: Optional[str]
    tags: list[str]
    source: str
    status: str
    priority: int
    created_at: datetime
    scripts_count: int = 0

    class Config:
        from_attributes = True


# ── Script Schemas ────────────────────────────────────────────

class ScriptGenerate(BaseModel):
    idea_id: int
    platforms: list[str] = ["instagram", "tiktok", "linkedin"]


class ScriptResponse(BaseModel):
    id: int
    idea_id: int
    platform: str
    title: Optional[str]
    hook: Optional[str]
    body: Optional[str]
    cta: Optional[str]
    caption: Optional[str]
    hashtags: list[str]
    estimated_duration: Optional[int]
    status: str
    scheduled_for: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True


# ── Video Repurpose Schemas ───────────────────────────────────

class VideoRepurposeRequest(BaseModel):
    url: str
    auto_generate_scripts: bool = True


class VideoRepurposeResponse(BaseModel):
    id: int
    source_url: str
    source_title: Optional[str]
    source_channel: Optional[str]
    key_ideas: list
    repurposed_concepts: Optional[list] = []
    idea_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


# ── Brand Voice Schemas ───────────────────────────────────────

class BrandVoiceUpdate(BaseModel):
    tone_description: Optional[str] = None
    vocabulary_notes: Optional[str] = None
    example_scripts: Optional[list[str]] = None
    target_audience: Optional[str] = None
    content_pillars: Optional[list[str]] = None
    hooks_style: Optional[str] = None
    cta_style: Optional[str] = None
