"""
Mock University Dataset
Fallback data used when external APIs are unavailable.
Every entry mirrors the shape the ranking engine expects.
"""

from typing import List, Dict, Any


MOCK_UNIVERSITIES: List[Dict[str, Any]] = [
    {
        "name": "Massachusetts Institute of Technology (MIT)",
        "location": "Cambridge, MA",
        "country": "USA",
        "acceptance_rate": 3.96,
        "tuition_usd": 57986,
        "qs_world_rank": 1,
        "programs": ["Computer Science", "Engineering", "Mathematics", "Physics", "AI & Machine Learning"],
        "campus_setting": "urban",
        "university_size": "medium",
        "program_strength": "World-leading CS and AI research, Nobel laureates on faculty",
        "scholarships_available": True
    },
    {
        "name": "Stanford University",
        "location": "Stanford, CA",
        "country": "USA",
        "acceptance_rate": 3.68,
        "tuition_usd": 59750,
        "qs_world_rank": 3,
        "programs": ["Computer Science", "Business Administration", "Engineering", "Biology", "Economics"],
        "campus_setting": "suburban",
        "university_size": "medium",
        "program_strength": "Silicon Valley connections, top-tier entrepreneurship ecosystem",
        "scholarships_available": True
    },
    {
        "name": "University of Oxford",
        "location": "Oxford",
        "country": "UK",
        "acceptance_rate": 17.5,
        "tuition_usd": 52000,
        "qs_world_rank": 2,
        "programs": ["Computer Science", "Engineering", "Mathematics", "Physics", "Business"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Historic institution, deep research tradition, excellent CS department",
        "scholarships_available": True
    },
    {
        "name": "University of Cambridge",
        "location": "Cambridge",
        "country": "UK",
        "acceptance_rate": 19.2,
        "tuition_usd": 50000,
        "qs_world_rank": 4,
        "programs": ["Computer Science", "Engineering", "Mathematics", "Physics", "Natural Sciences"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Theoretical CS excellence, strong alumni network in tech",
        "scholarships_available": True
    },
    {
        "name": "University of Toronto",
        "location": "Toronto, ON",
        "country": "Canada",
        "acceptance_rate": 43.0,
        "tuition_usd": 38000,
        "qs_world_rank": 21,
        "programs": ["Computer Science", "Engineering", "Business Administration", "Medicine", "Mathematics"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Top Canadian university, strong AI and deep learning research",
        "scholarships_available": True
    },
    {
        "name": "University of Waterloo",
        "location": "Waterloo, ON",
        "country": "Canada",
        "acceptance_rate": 20.0,
        "tuition_usd": 35000,
        "qs_world_rank": 67,
        "programs": ["Computer Science", "Engineering", "Mathematics", "Business", "Physics"],
        "campus_setting": "suburban",
        "university_size": "large",
        "program_strength": "Exceptional co-op program, top CS internships at Google and Meta",
        "scholarships_available": True
    },
    {
        "name": "University of California, Berkeley",
        "location": "Berkeley, CA",
        "country": "USA",
        "acceptance_rate": 14.5,
        "tuition_usd": 44000,
        "qs_world_rank": 10,
        "programs": ["Computer Science", "Engineering", "Business", "Biology", "Economics"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Renowned CS program, proximity to Silicon Valley, strong research grants",
        "scholarships_available": True
    },
    {
        "name": "Carnegie Mellon University",
        "location": "Pittsburgh, PA",
        "country": "USA",
        "acceptance_rate": 15.6,
        "tuition_usd": 58000,
        "qs_world_rank": 25,
        "programs": ["Computer Science", "Engineering", "Business Administration", "Information Systems", "AI"],
        "campus_setting": "urban",
        "university_size": "medium",
        "program_strength": "Best CS program in USA, pioneering AI and robotics research",
        "scholarships_available": True
    },
    {
        "name": "National University of Singapore (NUS)",
        "location": "Singapore",
        "country": "Singapore",
        "acceptance_rate": 18.0,
        "tuition_usd": 45000,
        "qs_world_rank": 8,
        "programs": ["Computer Science", "Engineering", "Business Administration", "Data Science", "Mathematics"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Top Asian university, strong industry partnerships, affordable tuition",
        "scholarships_available": True
    },
    {
        "name": "ETH Zurich",
        "location": "Zurich",
        "country": "Switzerland",
        "acceptance_rate": 27.0,
        "tuition_usd": 20000,
        "qs_world_rank": 7,
        "programs": ["Computer Science", "Engineering", "Mathematics", "Physics", "Data Science"],
        "campus_setting": "urban",
        "university_size": "medium",
        "program_strength": "Europe best technical university, very low tuition, world-class AI lab",
        "scholarships_available": True
    },
    {
        "name": "Imperial College London",
        "location": "London",
        "country": "UK",
        "acceptance_rate": 14.0,
        "tuition_usd": 48000,
        "qs_world_rank": 6,
        "programs": ["Computer Science", "Engineering", "Mathematics", "Medicine", "Business"],
        "campus_setting": "urban",
        "university_size": "medium",
        "program_strength": "Top UK science university, strong industry connections in London",
        "scholarships_available": True
    },
    {
        "name": "University of Melbourne",
        "location": "Melbourne",
        "country": "Australia",
        "acceptance_rate": 35.0,
        "tuition_usd": 42000,
        "qs_world_rank": 22,
        "programs": ["Computer Science", "Engineering", "Business", "Law", "Medicine"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Leading Australian university, excellent post-grad outcomes",
        "scholarships_available": True
    },
    {
        "name": "University of Pakistan (LUMS)",
        "location": "Lahore",
        "country": "Pakistan",
        "acceptance_rate": 22.0,
        "tuition_usd": 12000,
        "qs_world_rank": 310,
        "programs": ["Computer Science", "Business Administration", "Engineering", "Economics", "Social Sciences"],
        "campus_setting": "suburban",
        "university_size": "medium",
        "program_strength": "Top Pakistani university, strong CS program, excellent alumni network",
        "scholarships_available": True
    },
    {
        "name": "McGill University",
        "location": "Montreal, QC",
        "country": "Canada",
        "acceptance_rate": 45.0,
        "tuition_usd": 30000,
        "qs_world_rank": 46,
        "programs": ["Computer Science", "Engineering", "Medicine", "Business", "Mathematics"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Top Canadian research university, bilingual environment",
        "scholarships_available": True
    },
    {
        "name": "Georgia Institute of Technology",
        "location": "Atlanta, GA",
        "country": "USA",
        "acceptance_rate": 21.0,
        "tuition_usd": 33000,
        "qs_world_rank": 33,
        "programs": ["Computer Science", "Engineering", "Business", "Mathematics", "Cybersecurity"],
        "campus_setting": "urban",
        "university_size": "large",
        "program_strength": "Exceptional CS and engineering program, strong industry recruiting",
        "scholarships_available": True
    }
]


def get_mock_universities(
    countries: list = None,
    max_tuition: float = None,
    major: str = None,
    campus_setting: str = None,
    university_size: str = None
) -> List[Dict[str, Any]]:
    """
    Filter mock universities by the given criteria.
    Returns all universities if no filters provided.
    """
    results = MOCK_UNIVERSITIES.copy()

    if countries:
        countries_lower = [c.lower() for c in countries]
        results = [u for u in results if u["country"].lower() in countries_lower]

    if max_tuition is not None:
        results = [u for u in results if u["tuition_usd"] <= max_tuition]

    if major:
        major_lower = major.lower()
        results = [u for u in results if any(major_lower in p.lower() for p in u["programs"])]

    if campus_setting:
        results = [u for u in results if u["campus_setting"].lower() == campus_setting.lower()]

    if university_size:
        results = [u for u in results if u["university_size"].lower() == university_size.lower()]

    return results
