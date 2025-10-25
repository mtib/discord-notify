# Discord Notify Server

A lightweight Docker-based Python server that forwards messages to Discord channels via webhooks.

## Behavior

- Listens on `/message/<channel>` for POST requests
- Expects JSON payload with `content` and `title` fields
- Routes messages to Discord webhooks based on channel configuration
- Returns 4xx errors for unconfigured channels or malformed requests

## Setup

1. **Configure routes**: Edit `routes.yml` with your Discord webhook URLs:
   ```yaml
   routes:
     general:
       webhook: "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
     alerts:
       webhook: "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
   ```

2. **Run with Docker Compose**:
   ```bash
   docker-compose up -d
   ```

3. **Send messages**:
   ```bash
   curl -X POST http://localhost:5000/message/general \
     -H "Content-Type: application/json" \
     -d '{"title": "Test", "content": "Hello Discord!"}'
   ```

## Docker Deployment

The server runs on port 5000 and mounts `routes.yml` as a read-only volume. Messages are sent as Discord embeds with the specified title and content.

## Health Check

Check server status at `GET /health`