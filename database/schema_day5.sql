-- ============================================================================
-- University Search Agent - Database Schema Updates
-- Day 5: Integration & Testing - Enhanced Logging
-- ============================================================================

-- Add profile_snapshot column to university_results table
-- This stores a snapshot of the user profile at the time of search
ALTER TABLE university_results 
ADD COLUMN IF NOT EXISTS profile_snapshot JSONB DEFAULT '{}';

-- Add search_metadata column for additional logging information
ALTER TABLE university_results 
ADD COLUMN IF NOT EXISTS search_metadata JSONB DEFAULT '{}';

-- Create index on profile_snapshot for querying
CREATE INDEX IF NOT EXISTS idx_university_results_profile_snapshot 
ON university_results USING GIN (profile_snapshot);

-- Create index on search_metadata
CREATE INDEX IF NOT EXISTS idx_university_results_search_metadata 
ON university_results USING GIN (search_metadata);

-- Add comment for documentation
COMMENT ON COLUMN university_results.profile_snapshot IS 
'Snapshot of user profile (gpa, test_scores, intended_major, etc.) at time of search';

COMMENT ON COLUMN university_results.search_metadata IS 
'Additional metadata: agent_version, processing_time_ms, result_count, etc.';
