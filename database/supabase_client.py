"""
Supabase Database Client
Manages connection to Supabase PostgreSQL database
"""

import os
from pathlib import Path
from supabase import create_client, Client
from dotenv import load_dotenv
from utils.error_handler import handle_api_errors
from database.mock_client import MockSupabaseClient
from utils.logger import logger

_dotenv_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=str(_dotenv_path), override=True)

_supabase_client = None

@handle_api_errors
def get_supabase_client() -> Client:
    """
    Get or create Supabase client singleton.
    Returns MockSupabaseClient if credentials are missing or invalid.
    """
    global _supabase_client
    
    if _supabase_client is None:
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")
        
        # Check for Mock Mode or invalid credentials
        use_mock = False
        if not supabase_url or not supabase_key:
            use_mock = True
        elif "your_supabase_url" in supabase_url or "your_supabase_key" in supabase_key:
             use_mock = True
        elif not isinstance(supabase_url, str) or not supabase_url.startswith(("http://", "https://")):
             use_mock = True
             
        if use_mock:
            logger.warning("Supabase credentials not found or invalid. Using MOCK DATABASE.")
            _supabase_client = MockSupabaseClient()
            return _supabase_client

        try:
            _supabase_client = create_client(supabase_url, supabase_key)
        except Exception as e:
            logger.error(f"Failed to create Supabase client: {e}. Falling back to Mock.")
            _supabase_client = MockSupabaseClient()
    
    return _supabase_client
