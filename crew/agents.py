# -*- coding: utf-8 -*-
"""
CrewAI Agents — Day 2-3 upgrade
Single agent with three tool capabilities:
  1. Profile query   (reads Supabase)
  2. Data source     (mock + filter)
  3. Ranking engine  (Safety/Target/Reach)
"""

import os
from crewai import Agent
from crew.tools import ProfileQueryTool, DataSourceTool, RankingTool


class UniversityMatchAgent:
    """
    AI agent that orchestrates the full university-search pipeline.
    Backed by Google Gemini via CrewAI.
    """

    def __init__(self):
        self.agent = Agent(
            role="University Admission Advisor",
            goal=(
                "Match students with universities that fit their academic profile "
                "and preferences. Classify each university as Safety, Target, or "
                "Reach, and explain why it is a good fit."
            ),
            backstory=(
                "You are an experienced university admissions advisor. "
                "You have access to a profile tool, a university-data tool, "
                "and a ranking tool. Use them in order:\n"
                "1. Fetch the student profile.\n"
                "2. Fetch filtered universities.\n"
                "3. Score and classify each university.\n"
                "Return a JSON array only."
            ),
            tools=[
                ProfileQueryTool(),
                DataSourceTool(),
                RankingTool(),
            ],
            llm="gemini/gemini-flash-latest",
            verbose=True,
            allow_delegation=False,
        )

    def get_agent(self) -> Agent:
        return self.agent
