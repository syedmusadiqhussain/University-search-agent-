# -*- coding: utf-8 -*-
"""
University Service — Day 2-3 upgrade
Orchestrates DB query → agent execution → result storage.
"""

import json
import re
import time
from datetime import datetime
from typing import Dict, Any, Optional
from database.supabase_client import get_supabase_client
from crew.agents import UniversityMatchAgent
from crew.tasks import UniversityMatchTask
from crewai import Crew
from utils.summary_generator import generate_summary, format_summary_for_report


class UniversityService:

    def __init__(self):
        self.supabase = get_supabase_client()
        self.agent_wrapper = UniversityMatchAgent()

    # -- public ---------------------------------------------------------

    def get_user_profile(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Read a single user_profile row."""
        try:
            resp = (
                self.supabase.table("user_profile")
                .select("*")
                .eq("user_id", user_id)
                .execute()
            )
            return resp.data[0] if resp.data else None
        except Exception as e:
            raise Exception(f"DB error fetching profile: {e}")

    def _extract_json(self, text: str) -> list:
        """Extract JSON list from text (handling Markdown code blocks)."""
        try:
            # Try parsing directly
            return json.loads(text)
        except json.JSONDecodeError:
            # Look for ```json ... ``` or [...]
            match = re.search(r'```json\s*(\[.*?\])\s*```', text, re.DOTALL)
            if match:
                try:
                    return json.loads(match.group(1))
                except:
                    pass
            
            # Look for just the first [...]
            match = re.search(r'(\[.*?\])', text, re.DOTALL)
            if match:
                try:
                    return json.loads(match.group(1))
                except:
                    pass
            
            # Fallback
            return [{"university_name": "Parse error", "match_score": 0, "category": "Uncategorized"}]


    def search_universities(self, user_id: str, preferences: Dict[str, Any]) -> Dict[str, Any]:
        """
        Full pipeline:
            1. Fetch profile (raises ValueError if missing)
            2. Kick off CrewAI agent
            3. Parse JSON array from agent output
            4. Generate structured summary
            5. Persist to university_results with profile snapshot and metadata
            6. Return payload
        """
        if self.supabase is None:
            self.supabase = get_supabase_client()
        if self.agent_wrapper is None:
            self.agent_wrapper = UniversityMatchAgent()
            
        start_time = time.time()
        profile = self.get_user_profile(user_id)
        if not profile:
            raise ValueError(f"User profile not found for user_id: {user_id}")

        # Create profile snapshot (exclude sensitive/internal fields)
        profile_snapshot = {
            "full_name": profile.get("full_name"),
            "country": profile.get("country"),
            "gpa": profile.get("gpa"),
            "test_scores": profile.get("test_scores", {}),
            "intended_major": profile.get("intended_major"),
            "snapshot_timestamp": datetime.utcnow().isoformat()
        }

        agent = self.agent_wrapper.get_agent()
        task  = UniversityMatchTask.create_match_task(agent, profile, preferences)

        crew = Crew(agents=[agent], tasks=[task], verbose=True)
        raw  = str(crew.kickoff())

        universities = self._extract_json(raw)
        processing_time_ms = int((time.time() - start_time) * 1000)

        # Generate structured summary
        summaries = generate_summary(universities)

        # Prepare search metadata
        search_metadata = {
            "agent_version": "2.0.0",
            "processing_time_ms": processing_time_ms,
            "result_count": len(universities),
            "search_timestamp": datetime.utcnow().isoformat(),
            "preferences_summary": {
                "countries": preferences.get("preferred_countries", []),
                "budget_max": preferences.get("budget_max"),
                "campus_setting": preferences.get("campus_setting"),
                "university_size": preferences.get("university_size")
            }
        }
        # Store with enhanced logging and verify persistence
        record = {
            "user_id": user_id,
            "search_preferences": preferences,
            "recommended_universities": summaries,
            "profile_snapshot": profile_snapshot,
            "search_metadata": search_metadata
        }
        try:
            insert_resp = self.supabase.table("university_results").insert(record).execute()
            inserted_id = None
            persisted = False
            if insert_resp and getattr(insert_resp, "data", None):
                row = insert_resp.data[0] if len(insert_resp.data) > 0 else None
                inserted_id = row.get("id") if isinstance(row, dict) else None
                if inserted_id:
                    verify = (
                        self.supabase.table("university_results")
                        .select("id")
                        .eq("id", inserted_id)
                        .limit(1)
                        .execute()
                    )
                    persisted = bool(getattr(verify, "data", None))
            else:
                raise Exception("Insert did not return data")
        except Exception as e:
            raise Exception(f"DB error inserting results: {e}")
        
        # Return formatted report
        return {
            "user_id": user_id,
            "search_preferences": preferences,
            "report": format_summary_for_report(summaries),
            "metadata": search_metadata,
            "db_result": {
                "inserted": True if 'insert_resp' in locals() and getattr(insert_resp, 'data', None) else False,
                "persisted": persisted if 'persisted' in locals() else False,
                "insert_id": inserted_id
            }
        }

  
