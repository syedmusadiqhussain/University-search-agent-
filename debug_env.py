import os
from pathlib import Path
from dotenv import load_dotenv

# Replicate the path logic from database/supabase_client.py
_dotenv_path = Path("c:/Users/SyedMusadiq/Desktop/university serach/university-search-agent/.env")
print(f"Loading .env from: {_dotenv_path}")
load_dotenv(dotenv_path=str(_dotenv_path), override=True)

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

print(f"URL: '{url}'")
print(f"KEY: '{key}'")

if url:
    print(f"URL Type: {type(url)}")
    print(f"URL repr: {repr(url)}")
    print(f"Starts with http/https: {url.startswith(('http://', 'https://'))}")
else:
    print("URL is None or empty")
