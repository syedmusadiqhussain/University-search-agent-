# -*- coding: utf-8 -*-
"""
CrewAI Tasks — Day 2-3 upgrade
The task instructs the agent to use its three tools in sequence.
"""

from crewai import Task
from typing import Dict, Any


class UniversityMatchTask:

    @staticmethod
    def create_match_task(agent, user_profile: Dict[str, Any], preferences: Dict[str, Any]) -> Task:
        """
        Build the task prompt.  The agent already has access to tools;
        we just tell it *what* to do and *what* to return.
        """
        countries = preferences.get("preferred_countries", [])
        budget = preferences.get("budget_max", 0)
        campus = preferences.get("campus_setting", "")
        size   = preferences.get("university_size", "")
        major  = user_profile.get("intended_major", "")
        gpa    = user_profile.get("gpa", 0)
        uid    = user_profile.get("user_id", "")

        description = (
            f"You must complete the following steps in order:\n\n"
            f"1. Use the profile_query tool with user_id='{uid}' to fetch the full student profile.\n"
            f"2. Use the data_source tool with these filters:\n"
            f"     countries    = {countries}\n"
            f"     max_tuition  = {budget}\n"
            f"     major        = '{major}'\n"
            f"     campus_setting = '{campus}'\n"
            f"     university_size = '{size}'\n"
            f"3. Use the ranking_tool with:\n"
            f"     student_gpa        = {gpa}\n"
            f"     intended_major     = '{major}'\n"
            f"     universities_json  = (the JSON string returned by step 2)\n"
            f"     preferences_json   = {str(preferences).replace(chr(39), chr(34))}\n\n"
            f"Return the EXACT JSON array that the ranking_tool gives you. "
            f"Do NOT add any extra text, explanation, or markdown."
        )

        return Task(
            description=description,
            agent=agent,
            expected_output="A JSON array of ranked universities with match_score, category, and why_fit."
        )
