# n8n Workflow Templates

Import these into your n8n instance to automate your brand management.

## Planned Workflows

### 1. `daily-trending-scrape.json`
- **Schedule**: Every morning at 8 AM
- **Action**: Scrape trending topics from Reddit, Google Trends
- **Output**: Creates new ideas in the Brand Manager via API

### 2. `content-reminder.json`
- **Schedule**: Every day at 10 AM
- **Action**: Check for scripts in "reviewing" status
- **Output**: Send notification (Telegram/Slack/Email) with scripts to review

### 3. `auto-repurpose-queue.json`
- **Trigger**: Webhook when new idea is created
- **Action**: Auto-generate scripts for all platforms
- **Output**: Scripts ready for review in the dashboard

### 4. `weekly-content-report.json`
- **Schedule**: Every Sunday at 6 PM
- **Action**: Summarize weekly content production
- **Output**: Report of ideas created, scripts generated, content posted

## How to Import
1. Open your n8n instance
2. Go to Workflows → Import
3. Select the JSON file
4. Update credentials (API keys, webhook URLs)
5. Activate the workflow
