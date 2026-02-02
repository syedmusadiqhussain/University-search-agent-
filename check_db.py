import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

_dotenv_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=str(_dotenv_path), override=True)

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

print(f"Connecting to Supabase at {url}...")
client = create_client(url, key)

sql = """
-- User Profile Table (READ-ONLY)
CREATE TABLE IF NOT EXISTS user_profile (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    full_name TEXT NOT NULL,
    country TEXT NOT NULL,
    gpa FLOAT NOT NULL CHECK (gpa >= 0 AND gpa <= 4.0),
    test_scores JSONB NOT NULL DEFAULT '{}',
    intended_major TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- University Results Table (SEARCH LOGS)
CREATE TABLE IF NOT EXISTS university_results (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES user_profile(user_id) ON DELETE CASCADE,
    search_preferences JSONB NOT NULL DEFAULT '{}',
    recommended_universities JSONB NOT NULL DEFAULT '[]',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_university_results_user_id 
ON university_results(user_id);

CREATE INDEX IF NOT EXISTS idx_university_results_created_at 
ON university_results(created_at DESC);

-- Sample test data
INSERT INTO user_profile (user_id, full_name, country, gpa, test_scores, intended_major)
VALUES 
    (
        '550e8400-e29b-41d4-a716-446655440000', 
        'John Doe', 
        'USA', 
        3.8, 
        '{"SAT": 1450, "ACT": 32, "TOEFL": 110}', 
        'Computer Science'
    ),
    (
        '660e8400-e29b-41d4-a716-446655440001', 
        'Jane Smith', 
        'Canada', 
        3.9, 
        '{"SAT": 1520, "ACT": 34, "IELTS": 8.5}', 
        'Engineering'
    ),
    (
        '770e8400-e29b-41d4-a716-446655440002', 
        'Ahmed Khan', 
        'Pakistan', 
        3.7, 
        '{"SAT": 1380, "TOEFL": 105}', 
        'Business Administration'
    )
ON CONFLICT (user_id) DO NOTHING;

-- Day 5 Updates
ALTER TABLE university_results 
ADD COLUMN IF NOT EXISTS profile_snapshot JSONB DEFAULT '{}';

ALTER TABLE university_results 
ADD COLUMN IF NOT EXISTS search_metadata JSONB DEFAULT '{}';

CREATE INDEX IF NOT EXISTS idx_university_results_profile_snapshot 
ON university_results USING GIN (profile_snapshot);

CREATE INDEX IF NOT EXISTS idx_university_results_search_metadata 
ON university_results USING GIN (search_metadata);
"""

# The supabase-py client doesn't support executing raw SQL directly in the same way via 'rpc' unless a function is defined,
# OR we use the REST API to call a stored procedure.
# However, for setup, it's often easier to ask the user to run it in the SQL Editor.
# BUT, if we want to do it programmatically, we can try to use the 'rpc' if we had a function.
# Since we don't have a pre-defined function to run raw SQL, this script is mainly to SHOW what needs to be run.
# Wait! We can use the Postgres connection string if we had it, but we only have the REST URL.
# The Supabase Python client interacts via PostgREST. It cannot run DDL (CREATE TABLE) directly unless enabled.
# So, the best approach is to guide the user to run the SQL in the dashboard OR 
# if we really want to try, we can try to insert the data if the table exists.

print("Checking if user_profile exists by trying to select from it...")
try:
    resp = client.table("user_profile").select("count", count="exact").limit(1).execute()
    print("Table 'user_profile' exists.")
except Exception as e:
    print(f"Error accessing 'user_profile': {e}")
    print("It seems the table does not exist.")
    print("Please run the content of database/schema.sql and database/schema_day5.sql in your Supabase SQL Editor.")

