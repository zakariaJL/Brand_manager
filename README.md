# Brand Manager

AI-powered personal brand content management system. From raw ideas to scheduled posts — all in one dashboard.

## What It Does

**Idea Spark** — Type any thought (even a single sentence) and AI expands it into a full content concept with hooks, key points, and science tie-ins.

**Video Repurposer** — Paste a video link from YouTube, TikTok, or Instagram. AI extracts the key ideas and rewrites them in YOUR voice and style. Not copying — being inspired.

**Script Generator** — One idea becomes platform-specific scripts for Instagram Reels, TikTok, and LinkedIn, each optimized for that platform's format.

**Content Calendar** — Visualize your pipeline. Schedule, review, and track content across all platforms.

**Brand Voice** — Configure your tone, vocabulary, hooks style, and CTAs once. Every piece of AI-generated content sounds like you.

**Trending Scraper** — Discover trending topics in self-improvement, psychology, and entrepreneurship from Reddit and more.

**n8n Automations** — Schedule scraping, auto-generate scripts, get daily content reminders, and weekly reports.

## Architecture

```
brand-manager/
├── backend/          # FastAPI — AI services, API, database
│   ├── app/
│   │   ├── routers/  # API endpoints (ideas, repurpose, scripts, trending, voice)
│   │   ├── services/ # Gemini AI, video extraction, web scraping
│   │   ├── models/   # SQLAlchemy database models
│   │   └── schemas/  # Pydantic request/response schemas
│   └── main.py       # FastAPI app entry point
├── frontend/         # Next.js — Dashboard UI
│   └── src/app/      # Pages: dashboard, ideas, repurpose, scripts, calendar, settings
├── n8n/              # Automation workflow templates
└── docker-compose.yml
```

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 14, Tailwind CSS, TypeScript |
| Backend | FastAPI, SQLAlchemy, Python 3.12 |
| AI | Google Gemini Pro (ideation, scripting, repurposing) |
| Video | yt-dlp (transcript extraction) |
| Scraping | httpx, BeautifulSoup |
| Automation | n8n (self-hosted) |
| Database | SQLite (dev) / PostgreSQL (prod) |
| Queue | Redis + Celery (optional) |

## Quick Start

### Option 1: Docker (recommended)

```bash
# Clone and configure
cp .env.example .env
# Edit .env with your Gemini API key

# Start everything
docker compose up -d

# Dashboard: http://localhost:3000
# API Docs:  http://localhost:8000/docs
# n8n:       http://localhost:5678
```

### Option 2: Manual

```bash
# Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/ideas` | Create an idea (auto-expands with AI) |
| GET | `/api/v1/ideas` | List all ideas |
| POST | `/api/v1/ideas/{id}/generate-scripts` | Generate scripts from idea |
| POST | `/api/v1/repurpose` | Repurpose a video URL |
| GET | `/api/v1/scripts` | List all scripts |
| PATCH | `/api/v1/scripts/{id}` | Edit a script |
| GET | `/api/v1/trending` | Get trending topics |
| GET/PUT | `/api/v1/brand-voice` | Manage brand voice profile |

## Roadmap

### Phase 1 — Core (current)
- [x] Idea capture + AI expansion
- [x] Video repurposing pipeline
- [x] Multi-platform script generation
- [x] Brand voice configuration
- [x] Content calendar UI
- [x] Trending topic scraping

### Phase 2 — Automation
- [ ] n8n workflow: daily trending scrape
- [ ] n8n workflow: auto script generation
- [ ] n8n workflow: review reminders
- [ ] Scheduled posting via platform APIs

### Phase 3 — Intelligence
- [ ] Analytics tracking (what performs well)
- [ ] AI learning from your best content
- [ ] Competitor content monitoring
- [ ] Viral format detection

### Phase 4 — Scale
- [ ] YouTube support (long-form scripts)
- [ ] A/B testing for hooks
- [ ] Team collaboration
- [ ] Mobile app (React Native)

## Configuration

### Brand Voice (Settings page)

This is the most important configuration. Fill in:
- **Tone**: How you talk (e.g., "motivational, science-backed, direct")
- **Audience**: Who you're talking to
- **Content Pillars**: Your key topics
- **Hook Style**: How you open videos
- **CTA Style**: How you close videos
- **Vocabulary**: Words you use and avoid

The more detailed this is, the better AI outputs will match your voice.

## License

MIT
