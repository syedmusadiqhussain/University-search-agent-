-- ============================================================================
-- University Search Agent - Database Schema
-- Day 1: Setup & Foundations
-- ============================================================================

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
