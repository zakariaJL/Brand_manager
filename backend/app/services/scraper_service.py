"""
Scraper Service — Find trending topics and content ideas in your niche.
Scrapes Reddit, Google Trends, and other sources for inspiration.
"""

import httpx
from datetime import datetime
from app.config import get_settings

settings = get_settings()


class ScraperService:
    """Scrape trending topics and content ideas from multiple sources."""

    # Subreddits relevant to self-improvement / psychology / business
    REDDIT_SUBS = [
        "selfimprovement", "getdisciplined", "Entrepreneur",
        "psychology", "productivity", "getmotivated",
        "DecidingToBeBetter", "socialskills", "startups",
    ]

    async def get_reddit_trending(self, limit: int = 20) -> list[dict]:
        """Get trending posts from relevant subreddits."""
        results = []
        async with httpx.AsyncClient() as client:
            for sub in self.REDDIT_SUBS:
                try:
                    resp = await client.get(
                        f"https://www.reddit.com/r/{sub}/hot.json",
                        headers={"User-Agent": "BrandManager/1.0"},
                        params={"limit": limit // len(self.REDDIT_SUBS) + 1},
                        timeout=10,
                    )
                    if resp.status_code == 200:
                        data = resp.json()
                        for post in data.get("data", {}).get("children", []):
                            p = post.get("data", {})
                            results.append({
                                "topic": p.get("title", ""),
                                "source": f"reddit/r/{sub}",
                                "url": f"https://reddit.com{p.get('permalink', '')}",
                                "score": p.get("score", 0),
                                "num_comments": p.get("num_comments", 0),
                                "scraped_at": datetime.utcnow().isoformat(),
                            })
                except Exception:
                    continue

        # Sort by engagement
        results.sort(key=lambda x: x.get("score", 0), reverse=True)
        return results[:limit]

    async def search_topic(self, query: str) -> list[dict]:
        """Search for content ideas around a specific topic."""
        results = []
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(
                    f"https://www.reddit.com/search.json",
                    headers={"User-Agent": "BrandManager/1.0"},
                    params={"q": query, "sort": "relevance", "limit": 15},
                    timeout=10,
                )
                if resp.status_code == 200:
                    data = resp.json()
                    for post in data.get("data", {}).get("children", []):
                        p = post.get("data", {})
                        results.append({
                            "topic": p.get("title", ""),
                            "source": f"reddit/r/{p.get('subreddit', '')}",
                            "url": f"https://reddit.com{p.get('permalink', '')}",
                            "score": p.get("score", 0),
                            "scraped_at": datetime.utcnow().isoformat(),
                        })
            except Exception:
                pass

        return results

    async def get_all_trending(self) -> dict:
        """Aggregate trending topics from all sources."""
        reddit = await self.get_reddit_trending()

        return {
            "reddit": reddit,
            "total_ideas": len(reddit),
            "scraped_at": datetime.utcnow().isoformat(),
        }


# Singleton
scraper_service = ScraperService()
