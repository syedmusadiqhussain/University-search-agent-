# 🎓 University Search Agent
AI-powered admissions advisor that matches students to universities based on GPA, budget, preferences, and data-driven fit.  
Delivers smart rankings and compelling “Why it’s a fit” summaries to accelerate informed decisions.

## Table of Contents
- Overview
- Features
- Architecture
- Tech Stack
- Quick Start
- Configuration
- Run
- API
- Screenshots
- Roadmap
- Links

## Overview
University Search Agent is a Python/Flask application with CrewAI-powered agents using Google Gemini and Supabase. It fetches student profiles, filters universities, and applies ranking logic to classify results into Safety, Target, and Reach — including a clear, human-readable rationale for each recommendation.

## Features
- Smart ranking logic using GPA, tuition, and program signals
- Automated “Why it’s a fit” summaries for each university
- Real-time university data processing and filtering
- JSON-first API with structured reports
- Production polish: rate-limiting, caching, and colored logging

## Architecture
- Agent Orchestration (CrewAI):
  - ProfileQueryTool: Retrieves the student profile (e.g., GPA, intended major) from Supabase.
  - DataSourceTool: Filters curated university data by country, budget, campus setting, and size.
  - RankingTool: Scores and classifies universities as Safety/Target/Reach and generates fit explanations.
- Flow:
  1. Flask endpoint receives the search request with user_id and preferences.
  2. UniversityService loads the profile and assembles the CrewAI task.
  3. Crew runs the agent and tools in sequence, yielding a JSON array of ranked universities.
  4. Summary generator formats the results and metadata for API consumers and UI rendering.
- Data:
  - Supabase acts as the profile source and optionally stores result history and metadata.
  - Utility data includes curated university attributes (tuition, acceptance, campus setting, etc.).

## Tech Stack
- Python, Flask
- CrewAI (multi-agent orchestration)
- Google Gemini API (LLM reasoning and generation)
- Supabase (PostgreSQL-backed user profiles and results storage)

## Quick Start
```bash
# 1) Clone
git clone https://github.com/syedmusadiqhussain/University-search-agent-.git
cd University-search-agent-

# 2) Create & activate venv (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3) Install dependencies
pip install -r requirements.txt
```

## Configuration
Create a .env file in the project root:
```env
# Server
PORT=5000
FLASK_DEBUG=True
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# Supabase
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key

# Gemini API (either is accepted)
GOOGLE_API_KEY=your_google_gemini_api_key
# or
GEMINI_API_KEY=your_google_gemini_api_key
```

## Run
```bash
# Activate venv if not already
.\venv\Scripts\Activate.ps1

# Start the server
python app.py

# Open the UI
http://localhost:5000
```

## API
- Health
  - GET /
  - GET /health
- Search Universities
  - POST /search_universities
  - Body:
    ```json
    {
      "user_id": "550e8400-e29b-41d4-a716-446655440000",
      "preferences": {
        "preferred_countries": ["USA"],
        "budget_max": 50000,
        "campus_setting": "Urban",
        "university_size": "Large"
      }
    }
    ```
- Latest Results
  - GET /results/{user_id}
- Search History
  - GET /results/{user_id}/history?limit=5

## Screenshots
- UI Preview
  - Place a screenshot at: docs/screenshot-ui.png
  - Example reference:
    ```
    ![UI Screenshot](docs/screenshot-ui.png)
    ```

## Roadmap
- Scholarship Tracking: Surface scholarship availability and merit/need criteria.
- Application Deadline Alerts: Track deadlines and notify based on preferences.
- Program-Specific Signals: Weight rankings by program strength and specialization.
- Multi-Provider LLM Support: Optional adapters for different AI providers.
- Student Portfolio Integration: Pull projects/awards to strengthen fit rationale.

## Links
- Repository: https://github.com/syedmusadiqhussain/University-search-agent-.git
