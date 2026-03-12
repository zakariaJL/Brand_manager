"""
Gemini AI Service — The brain behind content generation.
Handles ideation, scripting, repurposing, and voice matching.
"""

import google.generativeai as genai
from app.config import get_settings

settings = get_settings()
genai.configure(api_key=settings.GEMINI_API_KEY)


class GeminiService:
    def __init__(self):
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)
        self.pro_model = genai.GenerativeModel(settings.GEMINI_PRO_MODEL)

    async def expand_idea(self, raw_idea: str, brand_voice: dict) -> dict:
        """Take a one-sentence spark and expand it into a full content concept."""
        prompt = f"""You are a content strategist for a personal brand focused on
self-improvement, psychology, discipline, and entrepreneurship.

BRAND VOICE:
- Tone: {brand_voice.get('tone_description', 'motivational, science-backed, direct')}
- Audience: {brand_voice.get('target_audience', 'young adults seeking self-improvement')}
- Content Pillars: {', '.join(brand_voice.get('content_pillars', ['discipline', 'psychology', 'business']))}

RAW IDEA: "{raw_idea}"

Expand this into a full content concept. Return a JSON object with:
{{
    "expanded_concept": "2-3 sentence description of the content idea",
    "category": "one of: self_improvement, psychology, discipline, business, build_in_public, science, motivation",
    "tags": ["relevant", "tags", "for", "this"],
    "hook_options": ["3 different hook options for opening the video"],
    "key_points": ["main points to cover in the script"],
    "science_reference": "relevant psychology/science study or concept to reference",
    "target_emotion": "what emotion should the viewer feel",
    "estimated_duration_seconds": 60,
    "platforms_best_fit": ["instagram", "tiktok", "linkedin"]
}}

Return ONLY the JSON, no markdown formatting."""

        response = await self.model.generate_content_async(prompt)
        return response.text

    async def generate_script(
        self, idea: dict, platform: str, brand_voice: dict
    ) -> dict:
        """Generate a full platform-specific script from an expanded idea."""

        platform_guidelines = {
            "instagram": "60-90 second reel. Strong visual hook in first 1.5s. Caption up to 2200 chars. Use line breaks. 20-30 hashtags.",
            "tiktok": "30-60 seconds ideal. Immediate hook. Conversational tone. Trending sounds reference. 3-5 hashtags.",
            "linkedin": "Text post OR video. Professional but authentic. Story-driven. 1300-1500 chars for text. 3-5 hashtags.",
            "youtube": "8-15 minutes. Strong thumbnail concept. Pattern interrupts every 30s. Detailed CTA."
        }

        prompt = f"""You are a scriptwriter for a personal brand creator.

BRAND VOICE:
- Tone: {brand_voice.get('tone_description', 'motivational, science-backed, direct')}
- Hook Style: {brand_voice.get('hooks_style', 'Start with a provocative question or surprising fact')}
- CTA Style: {brand_voice.get('cta_style', 'Direct but not pushy, encourage action')}
- Vocabulary: {brand_voice.get('vocabulary_notes', 'Simple, powerful words. No fluff.')}

PLATFORM: {platform.upper()}
GUIDELINES: {platform_guidelines.get(platform, '')}

CONTENT CONCEPT:
{idea}

Write a complete script. Return JSON:
{{
    "title": "working title for this content",
    "hook": "the first thing said/shown — must stop the scroll",
    "body": "the full script body with [VISUAL CUE] notes where relevant",
    "cta": "the closing call to action",
    "caption": "platform-specific caption",
    "hashtags": ["relevant", "hashtags"],
    "estimated_duration_seconds": 60,
    "thumbnail_idea": "concept for thumbnail if applicable",
    "b_roll_suggestions": ["visual suggestions to support the script"]
}}

Return ONLY the JSON, no markdown formatting."""

        response = await self.pro_model.generate_content_async(prompt)
        return response.text

    async def repurpose_video(
        self, transcript: str, source_title: str, brand_voice: dict
    ) -> dict:
        """Extract ideas from a video transcript and rewrite in your voice."""

        prompt = f"""You are helping a content creator repurpose ideas from other videos
into their OWN unique content with their OWN voice and perspective.

This is NOT about copying — it's about being INSPIRED by ideas and making them yours.

BRAND VOICE:
- Tone: {brand_voice.get('tone_description', 'motivational, science-backed, direct')}
- Content Pillars: {', '.join(brand_voice.get('content_pillars', ['discipline', 'psychology', 'business']))}
- Audience: {brand_voice.get('target_audience', 'young adults seeking self-improvement')}

SOURCE VIDEO: "{source_title}"
TRANSCRIPT:
{transcript[:8000]}

Extract the key ideas and create ORIGINAL content concepts. Return JSON:
{{
    "key_ideas_extracted": [
        "idea 1 from the video",
        "idea 2 from the video",
        "idea 3 from the video"
    ],
    "repurposed_concepts": [
        {{
            "original_idea": "the idea from the source",
            "your_angle": "how to make this yours with your unique perspective",
            "hook": "a hook for your version",
            "key_points": ["your points, in your voice"],
            "science_tie_in": "relevant psychology/science to add YOUR value",
            "platforms": ["best platforms for this piece"]
        }}
    ],
    "content_ideas_count": 3
}}

Return ONLY the JSON, no markdown formatting."""

        response = await self.pro_model.generate_content_async(prompt)
        return response.text

    async def batch_generate_captions(
        self, script: str, platforms: list[str], brand_voice: dict
    ) -> dict:
        """Take one script and generate platform-specific captions for all platforms."""

        prompt = f"""Given this script, generate optimized captions for each platform.

BRAND VOICE: {brand_voice.get('tone_description', 'motivational, science-backed, direct')}

SCRIPT: {script[:3000]}

PLATFORMS: {', '.join(platforms)}

Return JSON with a key for each platform:
{{
    "instagram": {{"caption": "...", "hashtags": [...]}},
    "tiktok": {{"caption": "...", "hashtags": [...]}},
    "linkedin": {{"caption": "...", "hashtags": [...]}}
}}

Return ONLY the JSON, no markdown formatting."""

        response = await self.model.generate_content_async(prompt)
        return response.text


# Singleton
gemini_service = GeminiService()
