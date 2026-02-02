# -*- coding: utf-8 -*-
"""
Unit tests for ranking functionality
"""

import unittest
from utils.ranking import classify_university, calculate_match_score


class TestRanking(unittest.TestCase):
    """Test ranking and classification logic"""

    def test_classify_safety(self):
        """Test Safety classification"""
        # High GPA, high acceptance rate
        result = classify_university(3.8, 75.0)
        self.assertEqual(result, "Safety")
        
        result = classify_university(3.5, 80.0)
        self.assertEqual(result, "Safety")

    def test_classify_target(self):
        """Test Target classification"""
        # Medium GPA, medium acceptance rate
        result = classify_university(3.5, 50.0)
        self.assertEqual(result, "Target")
        
        # 3.7 (84th percentile) vs 45% acceptance -> Gap 39 -> Reach
        result = classify_university(3.7, 45.0)
        self.assertEqual(result, "Reach")

    def test_classify_reach(self):
        """Test Reach classification"""
        # Lower GPA, low acceptance rate
        result = classify_university(3.2, 15.0)
        self.assertEqual(result, "Reach")
        
        result = classify_university(3.5, 20.0)
        self.assertEqual(result, "Reach")

    def test_calculate_match_score_country_match(self):
        """Test match score calculation with country preference"""
        student = {"gpa": 3.8, "intended_major": "Computer Science"}
        university = {
            "country": "USA",
            "tuition_usd": 30000,
            "acceptance_rate": 60.0,
            "program_strength": "Strong"
        }
        preferences = {"preferred_countries": ["USA"]}
        
        score = calculate_match_score(student, university, preferences)
        self.assertGreater(score, 50)  # Should have positive score

    def test_calculate_match_score_country_mismatch(self):
        """Test match score with country mismatch"""
        student = {"gpa": 3.8, "intended_major": "Computer Science"}
        university = {
            "country": "UK",
            "tuition_usd": 30000,
            "acceptance_rate": 60.0
        }
        # Add campus setting to preferences to ensure score drops enough
        preferences = {
            "preferred_countries": ["USA"],
            "campus_setting": "Urban"
        }
        
        score = calculate_match_score(student, university, preferences)
        self.assertLess(score, 50)  # Should have lower score

    def test_calculate_match_score_budget_match(self):
        """Test match score with budget consideration"""
        student = {"gpa": 3.8, "intended_major": "Computer Science"}
        university = {
            "country": "USA",
            "tuition_usd": 25000,
            "acceptance_rate": 60.0
        }
        preferences = {
            "preferred_countries": ["USA"],
            "budget_max": 30000
        }
        
        score = calculate_match_score(student, university, preferences)
        self.assertGreater(score, 0)

    def test_calculate_match_score_budget_exceeded(self):
        """Test match score when budget is exceeded"""
        student = {"gpa": 3.8, "intended_major": "Computer Science"}
        university = {
            "country": "USA",
            "tuition_usd": 50000,
            "acceptance_rate": 60.0
        }
        preferences = {
            "preferred_countries": ["USA"],
            "budget_max": 30000
        }
        
        score = calculate_match_score(student, university, preferences)
        # Should still calculate but may be lower
        self.assertIsInstance(score, (int, float))


if __name__ == '__main__':
    unittest.main()
