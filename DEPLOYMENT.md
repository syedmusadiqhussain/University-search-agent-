# Deployment Guide (v3.0.0)

## Overview
This document outlines the deployment strategy for the University Search Agent MVP.

## Prerequisites
- Python 3.11+
- Supabase Project (URL + Key)
- Google Gemini API Key
- Docker (optional)

## Environment Variables
Ensure `.env` is populated:
```ini
SUPABASE_URL=...
SUPABASE_KEY=...
GEMINI_API_KEY=...
FLASK_ENV=production
PORT=8000
```

## Option 1: Docker (Recommended)

1. **Build Image**
   ```bash
   docker build -t university-search-agent .
   ```

2. **Run Container**
   ```bash
   docker run -p 8000:8000 --env-file .env university-search-agent
   ```

## Option 2: Heroku / PaaS

1. **Procfile**
   Create a `Procfile`:
   ```
   web: gunicorn app:app
   ```

2. **Deploy**
   ```bash
   heroku create
   git push heroku main
   ```

## Option 3: Manual / VM

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   pip install gunicorn
   ```

2. **Run with Gunicorn**
   ```bash
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

## Health Check
Monitor the `/health` endpoint to ensure the service is running.

```bash
curl http://your-domain.com/health
```
