# -*- coding: utf-8 -*-
"""
Unit tests for profile query functionality
"""

import unittest
from unittest.mock import Mock, patch
from services.university_service import UniversityService


class TestProfileQuery(unittest.TestCase):
    """Test profile query operations"""

    def setUp(self):
        """Set up test fixtures"""
        with patch('services.university_service.get_supabase_client'):
            self.service = UniversityService()
            self.service.supabase = Mock()

    def test_get_user_profile_success(self):
        """Test successful profile retrieval"""
        mock_profile = {
            "user_id": "550e8400-e29b-41d4-a716-446655440000",
            "full_name": "John Doe",
            "country": "USA",
            "gpa": 3.8,
            "test_scores": {"SAT": 1450, "ACT": 32},
            "intended_major": "Computer Science"
        }
        
        mock_response = Mock()
        mock_response.data = [mock_profile]
        self.service.supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_response
        
        result = self.service.get_user_profile("550e8400-e29b-41d4-a716-446655440000")
        
        self.assertIsNotNone(result)
        self.assertEqual(result["full_name"], "John Doe")
        self.assertEqual(result["gpa"], 3.8)

    def test_get_user_profile_not_found(self):
        """Test profile not found scenario"""
        mock_response = Mock()
        mock_response.data = []
        self.service.supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_response
        
        result = self.service.get_user_profile("nonexistent-id")
        
        self.assertIsNone(result)

    def test_get_user_profile_database_error(self):
        """Test database error handling"""
        self.service.supabase.table.return_value.select.return_value.eq.return_value.execute.side_effect = Exception("Database connection failed")
        
        with self.assertRaises(Exception) as context:
            self.service.get_user_profile("550e8400-e29b-41d4-a716-446655440000")
        
        self.assertIn("DB error", str(context.exception))


if __name__ == '__main__':
    unittest.main()
