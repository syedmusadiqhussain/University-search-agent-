# -*- coding: utf-8 -*-
"""
Summary Generator — Day 5
Generates structured JSON output with university details and why_fit explanations.
Template-based, minimal text, no free-form opinions.
"""

from typing import Dict, Any, List


def generate_summary(universities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Generate structured summary for a list of universities.
    
    Args:
        universities: List of university dictionaries from ranking tool
        
    Returns:
        List of structured university summaries
    """
    summaries = []
    
    for uni in universities:
        summary = {
            "name": uni.get("university_name", "N/A"),
            "location": uni.get("location", "N/A"),
            "country": uni.get("country", "N/A"),
            "tuition": uni.get("tuition_usd"),
            "acceptance_rate": uni.get("acceptance_rate"),
            "programs": _extract_programs(uni),
            "why_fit": uni.get("why_fit", "Good fit based on your profile."),
            "category": uni.get("category", "N/A"),
            "match_score": uni.get("match_score", 0),
            "admission_likelihood": uni.get("admission_likelihood", "Medium"),
            "qs_world_rank": uni.get("qs_world_rank"),
            "scholarships_available": uni.get("scholarships_available", False)
        }
        summaries.append(summary)
    
    return summaries


def _extract_programs(uni: Dict[str, Any]) -> List[str]:
    """
    Extract program information from university data.
    Falls back to intended_major if program_strength is not available.
    """
    programs = []
    
    # Check for program_strength field
    program_strength = uni.get("program_strength")
    if program_strength and program_strength != "N/A":
        # If it's a string, try to parse it
        if isinstance(program_strength, str):
            # Simple extraction - look for common program indicators
            if "strong" in program_strength.lower() or "excellent" in program_strength.lower():
                # Try to extract major from context
                major = uni.get("intended_major") or "General"
                programs.append(major)
            else:
                programs.append(program_strength)
        elif isinstance(program_strength, list):
            programs.extend(program_strength)
    
    # Fallback to intended_major
    if not programs:
        major = uni.get("intended_major")
        if major and major != "N/A":
            programs.append(major)
    
    return programs if programs else ["General"]


def format_summary_for_report(summaries: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Format summaries into a report structure suitable for API responses.
    
    Args:
        summaries: List of university summaries
        
    Returns:
        Formatted report dictionary
    """
    return {
        "total_universities": len(summaries),
        "by_category": {
            "Safety": [s for s in summaries if s.get("category") == "Safety"],
            "Target": [s for s in summaries if s.get("category") == "Target"],
            "Reach": [s for s in summaries if s.get("category") == "Reach"]
        },
        "universities": summaries
    }
