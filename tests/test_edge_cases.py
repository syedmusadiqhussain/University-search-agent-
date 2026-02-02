# -*- coding: utf-8 -*-
"""
Edge case tests: missing data, conflicting preferences, etc.
"""

import unittest
from unittest.mock import Mock, patch
from services.university_service import UniversityService
from utils.ranking import calculate_match_score, classify_university


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error scenarios"""

    def setUp(self):
        """Set up test fixtures"""
        with patch('services.university_service.get_supabase_client'):
            self.service = UniversityService()
            self.service.supabase = Mock()

    def test_missing_profile_data(self):
        """Test handling of missing profile fields"""
        mock_profile = {
            "user_id": "550e8400-e29b-41d4-a716-446655440000",
            "full_name": "John Doe",
            # Missing gpa, test_scores, intended_major
        }
        
        mock_response = Mock()
        mock_response.data = [mock_profile]
        self.service.supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_response
        
        result = self.service.get_user_profile("550e8400-e29b-41d4-a716-446655440000")
        
        # Should return profile even with missing fields
        self.assertIsNotNone(result)
        self.assertIn("full_name", result)

    def test_conflicting_preferences(self):
        """Test handling of conflicting preferences"""
        student = {"gpa": 3.8, "intended_major": "Computer Science"}
        university = {
            "country": "USA",
            "tuition_usd": 40000,
            "acceptance_rate": 50.0
        }
        # Conflicting: wants USA but budget too low
        preferences = {
            "preferred_countries": ["USA"],
            "budget_max": 20000  # Lower than tuition
        }
        
        score = calculate_match_score(student, university, preferences)
        # Should still calculate a score (may be lower)
        self.assertIsInstance(score, (int, float))

    def test_empty_preferences(self):
        """Test with empty preferences"""
        student = {"gpa": 3.8, "intended_major": "Computer Science"}
        university = {
            "country": "USA",
            "tuition_usd": 30000,
            "acceptance_rate": 60.0
        }
        preferences = {}
        
        score = calculate_match_score(student, university, preferences)
        # Should still work with empty preferences
        self.assertIsInstance(score, (int, float))

    def test_invalid_gpa_classification(self):
        """Test classification with edge case GPA values"""
        # Very high GPA (4.0 -> 99th percentile) applying to very selective school (10% acceptance)
        # This should be a Reach, not Safety
        result = classify_university(4.0, 10.0)
        self.assertEqual(result, "Reach")
        
        # Very low GPA
        result = classify_university(2.0, 90.0)
        self.assertEqual(result, "Safety")  # High acceptance still makes it safety
        
        # Edge case: exactly at boundary
        result = classify_university(3.5, 50.0)
        self.assertIn(result, ["Target", "Reach"])

    def test_missing_university_fields(self):
        """Test ranking with missing university data"""
        student = {"gpa": 3.8, "intended_major": "Computer Science"}
        university = {
            "name": "Test University"
            # Missing country, tuition, acceptance_rate
        }
        preferences = {"preferred_countries": ["USA"]}
        
        # Should handle missing fields gracefully
        try:
            score = calculate_match_score(student, university, preferences)
            self.assertIsInstance(score, (int, float))
        except (KeyError, TypeError):
            self.fail("Should handle missing fields gracefully")

    def test_json_extraction_fallback(self):
        """Test JSON extraction with malformed input"""
        # Test with non-JSON string
        raw = "This is not JSON at all"
        result = self.service._extract_json(raw)
        
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["university_name"], "Parse error")

    def test_json_extraction_with_text(self):
        """Test JSON extraction with text around JSON"""
        raw = 'Here is some text [{"name": "MIT"}] and more text'
        result = self.service._extract_json(raw)
        
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)


if __name__ == '__main__':
    unittest.main()
