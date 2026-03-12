import enum
from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, DateTime, Enum, ForeignKey, JSON, Boolean
)
from sqlalchemy.orm import relationship
from app.models.database import Base


class ContentStatus(str, enum.Enum):
    IDEA = "idea"               # Raw spark, one sentence
    RESEARCHING = "researching" # AI is expanding it
    SCRIPTED = "scripted"       # Full script ready
    REVIEWING = "reviewing"     # You're reviewing it
    SCHEDULED = "scheduled"     # Queued for posting
    POSTED = "posted"           # Live
    ARCHIVED = "archived"       # Shelved for later


class Platform(str, enum.Enum):
    INSTAGRAM = "instagram"
    TIKTOK = "tiktok"
    LINKEDIN = "linkedin"
    YOUTUBE = "youtube"


class ContentCategory(str, enum.Enum):
    SELF_IMPROVEMENT = "self_improvement"
    PSYCHOLOGY = "psychology"
    DISCIPLINE = "discipline"
    BUSINESS = "business"
    BUILD_IN_PUBLIC = "build_in_public"
    SCIENCE = "science"
    MOTIVATION = "motivation"


# ── Core Models ──────────────────────────────────────────────


class Idea(Base):
    """Quick idea capture — even a single sentence spark."""
    __tablename__ = "ideas"

    id = Column(Integer, primary_key=True, index=True)
    raw_text = Column(Text, nullable=False)  # The original spark
    expanded_concept = Column(Text)           # AI-expanded version
    category = Column(Enum(ContentCategory))
    tags = Column(JSON, default=list)
    source = Column(String(50), default="manual")  # manual | video | scrape | trending
    status = Column(Enum(ContentStatus), default=ContentStatus.IDEA)
    priority = Column(Integer, default=0)     # 0=normal, 1=high, 2=urgent
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    scripts = relationship("Script", back_populates="idea", cascade="all, delete-orphan")


class Script(Base):
    """Full script generated from an idea, per platform."""
    __tablename__ = "scripts"

    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    platform = Column(Enum(Platform), nullable=False)
    title = Column(String(200))
    hook = Column(Text)          # First 3 seconds / first line
    body = Column(Text)          # Main script content
    cta = Column(Text)           # Call to action
    caption = Column(Text)       # Platform caption / description
    hashtags = Column(JSON, default=list)
    estimated_duration = Column(Integer)  # seconds
    status = Column(Enum(ContentStatus), default=ContentStatus.SCRIPTED)
    scheduled_for = Column(DateTime, nullable=True)
    posted_at = Column(DateTime, nullable=True)
    notes = Column(Text)         # Your personal notes
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    idea = relationship("Idea", back_populates="scripts")


class VideoRepurpose(Base):
    """Track videos you've repurposed into your own content."""
    __tablename__ = "video_repurposes"

    id = Column(Integer, primary_key=True, index=True)
    source_url = Column(String(500), nullable=False)
    source_title = Column(String(300))
    source_channel = Column(String(200))
    transcript = Column(Text)              # Extracted transcript
    key_ideas = Column(JSON, default=list) # AI-extracted main ideas
    repurposed_angle = Column(Text)        # How you'll make it yours
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class BrandVoice(Base):
    """Your personal brand voice profile — fed to AI for consistency."""
    __tablename__ = "brand_voice"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), default="default")
    tone_description = Column(Text)       # e.g. "direct, science-backed, motivational"
    vocabulary_notes = Column(Text)       # Words you use / avoid
    example_scripts = Column(JSON, default=list)  # Your best scripts as examples
    target_audience = Column(Text)
    content_pillars = Column(JSON, default=list)   # Your key topics
    hooks_style = Column(Text)            # How you open videos
    cta_style = Column(Text)              # How you close videos
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class TrendingTopic(Base):
    """Scraped trending topics in your niche."""
    __tablename__ = "trending_topics"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String(300), nullable=False)
    source = Column(String(100))          # reddit, twitter, google_trends, etc.
    category = Column(Enum(ContentCategory))
    relevance_score = Column(Integer, default=0)  # AI-scored 0-100
    url = Column(String(500))
    scraped_at = Column(DateTime, default=datetime.utcnow)
    used = Column(Boolean, default=False)
