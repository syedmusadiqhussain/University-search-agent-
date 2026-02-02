# -*- coding: utf-8 -*-
"""
CrewAI Custom Tools — Day 2-3
Three tools the agent can invoke at runtime.
"""

import json
from typing import Any, Type
from pydantic import BaseModel
from crewai.tools import BaseTool
from database.supabase_client import get_supabase_client
from utils.mock_data import get_mock_universities
from utils.ranking import classify_university, calculate_match_score


# --- Schemas (CrewAI requires a Pydantic input schema per tool) -----------

class ProfileInput(BaseModel):
    user_id: str


class DataSourceInput(BaseModel):
    countries: list = []
    max_tuition: float = 0
    major: str = ""
    campus_setting: str = ""
    university_size: str = ""


class RankingInput(BaseModel):
    student_gpa: float
    intended_major: str
    universities_json: str       # JSON string of university list
    preferences_json: str        # JSON string of preferences


# --- Tool 1: ProfileQueryTool ---------------------------------------------

class ProfileQueryTool(BaseTool):
    """Fetch a student profile from Supabase by user_id (read-only)."""

    name: str = "profile_query"
    description: str = (
        "Fetches the student profile from the database given a user_id. "
        "Returns full_name, country, gpa, test_scores, intended_major."
    )
    args_schema: Type[BaseModel] = ProfileInput

    def _run(self, user_id: str) -> str:
        try:
            client = get_supabase_client()
            resp = client.table("user_profile").select("*").eq("user_id", user_id).execute()
            if resp.data:
                return json.dumps(resp.data[0])
            return json.dumps({"error": "Profile not found"})
        except Exception as e:
            return json.dumps({"error": str(e)})


# --- Tool 2: DataSourceTool -----------------------------------------------

class DataSourceTool(BaseTool):
    """Return universities filtered by country, tuition, major, etc."""

    name: str = "data_source"
    description: str = (
        "Retrieves a list of universities filtered by the given criteria. "
        "Pass countries as a list, max_tuition in USD, major as a string, etc."
    )
    args_schema: Type[BaseModel] = DataSourceInput

    def _run(
        self,
        countries: list = None,
        max_tuition: float = None,
        major: str = None,
        campus_setting: str = None,
        university_size: str = None,
    ) -> str:
        universities = get_mock_universities(
            countries=countries,
            max_tuition=max_tuition if max_tuition and max_tuition > 0 else None,
            major=major if major else None,
            campus_setting=campus_setting if campus_setting else None,
            university_size=university_size if university_size else None,
        )
        return json.dumps(universities)


# --- Tool 3: RankingTool --------------------------------------------------

class RankingTool(BaseTool):
    """Score and classify every university as Safety / Target / Reach."""

    name: str = "ranking_tool"
    description: str = (
        "Takes a student GPA, intended major, a JSON list of universities, "
        "and a JSON preferences dict. Returns each university enriched with "
        "match_score, category (Safety/Target/Reach), and why_fit text."
    )
    args_schema: Type[BaseModel] = RankingInput

    def _run(
        self,
        student_gpa: float,
        intended_major: str,
        universities_json: str,
        preferences_json: str,
    ) -> str:
        try:
            universities = json.loads(universities_json)
            preferences = json.loads(preferences_json)
        except json.JSONDecodeError as e:
            return json.dumps({"error": f"JSON parse error: {e}"})

        student = {"gpa": student_gpa, "intended_major": intended_major}
        ranked = []

        for uni in universities:
            match_score = calculate_match_score(student, uni, preferences)
            category = classify_university(student_gpa, uni.get("acceptance_rate", 50))

            likelihood_map = {"Safety": "High", "Target": "Medium", "Reach": "Low"}

            why_fit = _build_why_fit(student, uni, category)

            ranked.append({
                "university_name": uni.get("name"),
                "location": uni.get("location"),
                "country": uni.get("country"),
                "category": category,
                "match_score": match_score,
                "acceptance_rate": uni.get("acceptance_rate"),
                "tuition_usd": uni.get("tuition_usd"),
                "qs_world_rank": uni.get("qs_world_rank"),
                "program_strength": uni.get("program_strength"),
                "why_fit": why_fit,
                "admission_likelihood": likelihood_map.get(category, "Medium"),
                "scholarships_available": uni.get("scholarships_available", False),
            })

        # Sort: highest match_score first
        ranked.sort(key=lambda x: x["match_score"], reverse=True)
        return json.dumps(ranked)


def _build_why_fit(student: dict, uni: dict, category: str) -> str:
    """Generate a template-based explanation (no free-form AI opinion)."""
    gpa = student.get("gpa", 0)
    major = student.get("intended_major", "your chosen field")
    uni_name = uni.get("name", "this university")
    acceptance = uni.get("acceptance_rate", 0)

    templates = {
        "Safety": (
            f"{uni_name} has a {acceptance}% acceptance rate, well above your "
            f"profile level. Your {gpa} GPA positions you strongly. "
            f"Solid choice in {major}."
        ),
        "Target": (
            f"Your {gpa} GPA aligns with {uni_name}'s admitted student range "
            f"(acceptance rate {acceptance}%). Competitive but achievable — "
            f"a strong fit for {major}."
        ),
        "Reach": (
            f"{uni_name} is highly selective ({acceptance}% acceptance). "
            f"Your {gpa} GPA makes you a viable candidate. Strengthen your "
            f"application with unique projects or leadership in {major}."
        ),
    }
    return templates.get(category, "Good fit based on your profile.")
