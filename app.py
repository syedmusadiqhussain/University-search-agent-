# -*- coding: utf-8 -*-
"""
University Search Agent — Flask Application
Day 4-5: Production Polish
"""

import os
import sys
import signal

# Windows compatibility fix for CrewAI/signal
if sys.platform == 'win32':
    # Define missing signals on Windows to avoid AttributeError in libraries like crewai
    # Common Unix signals not available on Windows
    missing_signals = [
        'SIGHUP', 'SIGTSTP', 'SIGQUIT', 'SIGCONT', 
        'SIGUSR1', 'SIGUSR2', 'SIGPIPE', 'SIGALRM', 'SIGTERM'
    ]
    for sig in missing_signals:
        if not hasattr(signal, sig):
            setattr(signal, sig, 1)  # Dummy value


from flask import Flask, jsonify, render_template
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_caching import Cache
from dotenv import load_dotenv
from routes.search_routes import search_bp
from utils.logger import logger

load_dotenv()

if not os.getenv("GOOGLE_API_KEY") and os.getenv("GEMINI_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)
CORS(app)
app.config["JSON_SORT_KEYS"] = False

# Setup Rate Limiting
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://"
)

# Setup Caching
cache = Cache(config={'CACHE_TYPE': 'SimpleCache'})
cache.init_app(app)

app.register_blueprint(search_bp)

# Error Handlers
@app.errorhandler(404)
def not_found(error):
    # If request is API, return JSON
    if '/static/' in str(error) or '/favicon' in str(error):
         return jsonify({
            "error": "Not Found",
            "message": "The requested resource does not exist.",
            "status": 404
        }), 404
    # Check if Accept header prefers JSON (for API clients)
    from flask import request
    if request.path.startswith('/api/') or request.accept_mimetypes.accept_json and not request.accept_mimetypes.accept_html:
         return jsonify({
            "error": "Not Found",
            "message": "The requested resource does not exist.",
            "status": 404
        }), 404
    
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal Server Error: {error}")
    from flask import request
    if request.path.startswith('/api/') or request.accept_mimetypes.accept_json and not request.accept_mimetypes.accept_html:
        return jsonify({
            "error": "Internal Server Error",
            "message": "An unexpected error occurred.",
            "status": 500
        }), 500
    return render_template('500.html'), 500

@app.route("/", methods=["GET"])
def index():
    logger.info("Serving Frontend")
    return render_template('index.html')

@app.route("/about", methods=["GET"])
def about():
    return render_template('about.html')

@app.route("/health", methods=["GET"])
def health():
    return {
        "status": "healthy",
        "database": "Supabase PostgreSQL",
        "ai_provider": "Google Gemini",
        "agent_framework": "CrewAI",
        "tools": ["profile_query", "data_source", "ranking_tool"]
    }, 200


if __name__ == "__main__":
    port  = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    import sys
    import io
    # Set UTF-8 encoding for Windows console
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

    logger.info("Starting University Search Agent API v3.0")
    print("""
    +-----------------------------------------------------------+
    |   University Search Agent API  v3.0                       |
    |   Day 4-5 — Production Ready                              |
    +-----------------------------------------------------------+
    |                                                           |
    |   Features:                                               |
    |     • Profile Query Tool   → reads Supabase               |
    |     • Data Source Tool     → 15 universities + filters   |
    |     • Ranking Tool         → Safety / Target / Reach      |
    |     • Summary Generator    → Structured JSON output       |
    |     • Enhanced Logging     → Colored + File               |
    |                                                           |
    |   Endpoints:                                              |
    |     GET  /                         → health               |
    |     GET  /health                   → detailed health      |
    |     POST /search_universities      → run search           |
    |     GET  /results/{user_id}        → latest result        |
    |     GET  /results/{user_id}/history → full history        |
    |                                                           |
    |   Testing:                                                |
    |     python -m pytest tests/        → run all tests        |
    |                                                           |
    +-----------------------------------------------------------+
    
    [SUCCESS] Happy coding!
    """)

    app.run(host="0.0.0.0", port=port, debug=debug)
