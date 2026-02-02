# 🎓 University Search Agent - Day 5

## Overview

University Search Agent API with CrewAI integration, structured reporting, enhanced logging, and comprehensive testing.

## Features

### Day 1-2: Core Functionality
- ✅ Flask REST API server
- ✅ Supabase PostgreSQL integration
- ✅ CrewAI with Google Gemini
- ✅ Profile Query Tool
- ✅ Data Source Connector (15 universities)
- ✅ Safety / Target / Reach Ranking

### Day 5: Integration & Testing
- ✅ **Summary Generator** - Structured JSON output with name, location, tuition, acceptance rate, programs, and why_fit
- ✅ **Enhanced Logging** - Profile snapshots stored with each search, search metadata tracking
- ✅ **Comprehensive Testing** - Unit tests, integration tests, edge case tests
- ✅ **Error Monitoring** - Structured logging with error tracking

## Quick Start

### 1. Configure Environment
```powershell
# Edit .env file with your credentials
notepad .env
```

Add your API keys:
- `SUPABASE_URL`
- `SUPABASE_KEY`
- `GOOGLE_API_KEY`
- `LOG_LEVEL` (optional, default: INFO)
- `LOG_FILE` (optional, default: logs/app.log)

### 2. Setup Database
1. Go to Supabase SQL Editor
2. Run `database/schema.sql` (Day 1 schema)
3. Run `database/schema_day5.sql` (Day 5 enhancements)

### 3. Install Dependencies
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 4. Run Application
```powershell
.\run.ps1
```

Or manually:
```powershell
.\venv\Scripts\Activate.ps1
python app.py
```

## Testing

### Run All Tests
```powershell
python -m pytest tests/ -v
```

### Run Specific Test Suite
```powershell
# Unit tests
python -m pytest tests/test_profile_query.py -v
python -m pytest tests/test_ranking.py -v

# Integration tests
python -m pytest tests/test_integration.py -v

# Edge case tests
python -m pytest tests/test_edge_cases.py -v
```

### Run with Coverage
```powershell
python -m pytest tests/ --cov=services --cov=utils --cov-report=html
```

## API Endpoints

### Health Check
```powershell
curl http://localhost:5000/
```

### Search Universities
```powershell
curl -X POST http://localhost:5000/search_universities `
  -H "Content-Type: application/json" `
  -d '{
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "preferences": {
      "preferred_countries": ["USA"],
      "budget_max": 50000,
      "campus_setting": "Urban",
      "university_size": "Large"
    }
  }'
```

### Get Latest Results
```powershell
curl http://localhost:5000/results/550e8400-e29b-41d4-a716-446655440000
```

### Get Search History
```powershell
curl http://localhost:5000/results/550e8400-e29b-41d4-a716-446655440000/history?limit=5
```

## Response Format

### Search Response
```json
{
  "success": true,
  "data": {
    "user_id": "...",
    "search_preferences": {...},
    "report": {
      "total_universities": 10,
      "by_category": {
        "Safety": [...],
        "Target": [...],
        "Reach": [...]
      },
      "universities": [...]
    },
    "metadata": {
      "agent_version": "2.0.0",
      "processing_time_ms": 1234,
      "result_count": 10,
      "search_timestamp": "..."
    }
  }
}
```

### University Summary Format
```json
{
  "name": "MIT",
  "location": "Cambridge, MA",
  "country": "USA",
  "tuition": 53790,
  "acceptance_rate": 7.3,
  "programs": ["Computer Science"],
  "why_fit": "MIT is highly selective (7.3% acceptance)...",
  "category": "Reach",
  "match_score": 85,
  "admission_likelihood": "Low",
  "qs_world_rank": 1,
  "scholarships_available": true
}
```

## Logging

Logs are written to:
- **Console**: INFO level and above
- **File**: `logs/app.log` (all levels)
- **Errors**: `logs/errors.log` (ERROR and above)

### Log Format
```
2024-01-15 10:30:45 - app - INFO - SEARCH_EVENT: {'event_type': 'search_started', 'user_id': '...', ...}
```

## Database Schema

### Enhanced Logging Fields (Day 5)
- `profile_snapshot` (JSONB) - Snapshot of user profile at search time
- `search_metadata` (JSONB) - Processing time, result count, agent version, etc.

## Deployment

### Environment Variables
```env
PORT=5000
FLASK_DEBUG=False
LOG_LEVEL=INFO
LOG_FILE=logs/app.log
SUPABASE_URL=your_url
SUPABASE_KEY=your_key
GOOGLE_API_KEY=your_key
```

### Production Deployment
1. Set `FLASK_DEBUG=False`
2. Configure proper logging paths
3. Set up error monitoring (check `logs/errors.log`)
4. Use gunicorn for production:
   ```powershell
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

## Project Structure

```
university-search-agent/
├── app.py                 # Flask application
├── routes/               # API routes
├── services/             # Business logic
├── crew/                 # CrewAI agents, tasks, tools
├── database/             # Database schema and client
├── utils/                # Utilities (ranking, summary, logging)
├── tests/                # Test suite
│   ├── test_profile_query.py
│   ├── test_ranking.py
│   ├── test_integration.py
│   └── test_edge_cases.py
└── logs/                 # Log files (created at runtime)
```

## What's Included

✅ Flask REST API server  
✅ Supabase PostgreSQL integration  
✅ CrewAI with Google Gemini  
✅ Profile Query Tool  
✅ Data Source Connector  
✅ Safety / Target / Reach Ranking  
✅ **Summary Generator (Day 5)**  
✅ **Enhanced Logging with Profile Snapshots (Day 5)**  
✅ **Comprehensive Test Suite (Day 5)**  
✅ **Error Monitoring (Day 5)**  
