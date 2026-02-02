"""
Ranking & Classification Engine
Classifies universities as Safety / Target / Reach and scores each match.
"""

from typing import Dict, Any


# --- GPA ? Percentile Lookup ----------------------------------------------
# Simplified mapping.  Linear interpolation fills the gaps.
_GPA_PERCENTILE_TABLE = {
    4.0: 99, 3.9: 96, 3.8: 90, 3.7: 84,
    3.6: 77, 3.5: 70, 3.4: 63, 3.3: 56,
    3.2: 49, 3.1: 42, 3.0: 35, 2.9: 28,
    2.8: 22, 2.7: 17, 2.6: 13, 2.5: 10,
}


def _gpa_to_percentile(gpa: float) -> float:
    """Convert a GPA value to an approximate national percentile."""
    gpa = round(min(max(gpa, 0.0), 4.0), 1)
    if gpa in _GPA_PERCENTILE_TABLE:
        return float(_GPA_PERCENTILE_TABLE[gpa])
    # fallback: linear between 0-10 percentile for very low GPAs
    return max(1.0, gpa * 2.5)


def classify_university(student_gpa: float, acceptance_rate: float) -> str:
    """
    Classify a university into Safety / Target / Reach based on
    the student GPA percentile vs the university acceptance rate.

    Rules:
        Safety  ? acceptance_rate  >  student_percentile
        Target  ? acceptance_rate  >= student_percentile - 25
        Reach   ? acceptance_rate  <  student_percentile - 25
    """
    percentile = _gpa_to_percentile(student_gpa)

    # Adjusted logic to handle high GPA students applying to high acceptance schools
    if acceptance_rate > percentile or acceptance_rate > 70:
        return "Safety"
    elif acceptance_rate >= (percentile - 25):
        return "Target"
    else:
        return "Reach"


def calculate_match_score(
    student: Dict[str, Any],
    university: Dict[str, Any],
    preferences: Dict[str, Any]
) -> int:
    """
    Calculate a 0-100 match score.

    Weights:
        Academic Fit       40 %   ? GPA vs acceptance rate gap
        Preference Match   30 %   ? country, budget, campus, size
        Program Fit        20 %   ? does the uni offer the student major?
        Location Fit       10 %   ? campus_setting match
    """
    score = 0.0

    # -- 1. Academic Fit (40 pts) --------------------------------------
    student_gpa = student.get("gpa", 0.0)
    acceptance = university.get("acceptance_rate", 50.0)
    percentile = _gpa_to_percentile(student_gpa)

    # Smaller gap = better fit; perfect if acceptance � percentile
    gap = abs(percentile - acceptance)
    academic = max(0, 40 - (gap * 0.6))          # lose 0.6 pts per % gap
    score += academic

    # -- 2. Preference Match (30 pts) ----------------------------------
    pref_score = 0.0

    # Country match (15 pts)
    pref_countries = preferences.get("preferred_countries", [])
    if pref_countries:
        if university.get("country", "").lower() in [c.lower() for c in pref_countries]:
            pref_score += 15
    else:
        pref_score += 15  # no filter = full marks

    # Budget match (15 pts)
    budget_max = preferences.get("budget_max", None)
    if budget_max:
        if university.get("tuition_usd", 0) <= budget_max:
            pref_score += 15
    else:
        pref_score += 15

    score += pref_score

    # -- 3. Program Fit (20 pts) ---------------------------------------
    major = student.get("intended_major", "").lower()
    uni_programs = [p.lower() for p in university.get("programs", [])]

    if major and any(major in p for p in uni_programs):
        score += 20
    elif major:
        score += 5   # partial credit: uni exists but major not listed

    # -- 4. Location / Campus Fit (10 pts) -----------------------------
    pref_campus = preferences.get("campus_setting", "").lower()
    if pref_campus and university.get("campus_setting", "").lower() == pref_campus:
        score += 10
    elif not pref_campus:
        score += 10  # no preference = full marks

    return int(min(round(score), 100))
