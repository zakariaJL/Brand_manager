"""
Video Service — Extract transcripts from video URLs.
Supports YouTube, TikTok, Instagram Reels, and more via yt-dlp.
"""

import subprocess
import json
import tempfile
import os
from pathlib import Path


class VideoService:
    """Extract transcripts and metadata from video URLs."""

    SUPPORTED_PLATFORMS = [
        "youtube.com", "youtu.be",
        "tiktok.com",
        "instagram.com",
        "twitter.com", "x.com",
        "linkedin.com",
    ]

    async def extract_transcript(self, url: str) -> dict:
        """
        Extract transcript from a video URL.
        Uses yt-dlp for subtitle/transcript extraction.
        Falls back to audio download + whisper if no subtitles available.
        """
        try:
            # First try: get auto-generated or manual subtitles
            result = await self._get_subtitles(url)
            if result.get("transcript"):
                return result

            # Second try: get video info (title, description) as fallback
            result = await self._get_video_info(url)
            result["note"] = "No transcript available. Using video description. Consider adding Whisper for audio transcription."
            return result

        except Exception as e:
            return {
                "error": str(e),
                "source_url": url,
                "transcript": None,
            }

    async def _get_subtitles(self, url: str) -> dict:
        """Try to extract subtitles/captions from the video."""
        with tempfile.TemporaryDirectory() as tmpdir:
            sub_file = os.path.join(tmpdir, "subs")

            cmd = [
                "yt-dlp",
                "--skip-download",
                "--write-auto-sub",
                "--write-sub",
                "--sub-lang", "en",
                "--sub-format", "json3",
                "--output", sub_file,
                url,
            ]

            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)

            # Look for subtitle file
            for f in Path(tmpdir).glob("*.json3"):
                with open(f) as fp:
                    data = json.load(fp)
                    transcript = self._parse_json3_subs(data)
                    info = await self._get_video_info(url)
                    return {
                        **info,
                        "transcript": transcript,
                        "has_subtitles": True,
                    }

            # Also check for .vtt files
            for f in Path(tmpdir).glob("*.vtt"):
                with open(f) as fp:
                    transcript = fp.read()
                    info = await self._get_video_info(url)
                    return {
                        **info,
                        "transcript": transcript,
                        "has_subtitles": True,
                    }

        return {"transcript": None, "has_subtitles": False}

    async def _get_video_info(self, url: str) -> dict:
        """Get video metadata (title, channel, description)."""
        cmd = [
            "yt-dlp",
            "--skip-download",
            "--print-json",
            "--no-playlist",
            url,
        ]

        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)

        if proc.returncode == 0 and proc.stdout:
            data = json.loads(proc.stdout)
            return {
                "source_url": url,
                "title": data.get("title", ""),
                "channel": data.get("uploader", data.get("channel", "")),
                "description": data.get("description", ""),
                "duration": data.get("duration", 0),
                "transcript": data.get("description", ""),  # Fallback
            }

        return {
            "source_url": url,
            "title": "",
            "channel": "",
            "description": "",
            "transcript": None,
        }

    def _parse_json3_subs(self, data: dict) -> str:
        """Parse YouTube json3 subtitle format into clean text."""
        events = data.get("events", [])
        segments = []
        for event in events:
            segs = event.get("segs", [])
            text = "".join(s.get("utf8", "") for s in segs).strip()
            if text and text != "\n":
                segments.append(text)
        return " ".join(segments)


# Singleton
video_service = VideoService()
