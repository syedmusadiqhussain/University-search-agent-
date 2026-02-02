# -*- coding: utf-8 -*-
"""
Integration tests with sample student profiles
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
from services.university_service import UniversityService


class TestIntegration(unittest.TestCase):
    """Integration tests for full search pipeline"""

    def setUp(self):
        """Set up test fixtures"""
        with patch('services.university_service.get_supabase_client'):
            self.service = UniversityService()
            self.service.supabase = Mock()

    @patch('services.university_service.UniversityMatchAgent')
    @patch('services.university_service.Crew')
    @patch('crew.tasks.Task')
    def test_search_with_sample_profile(self, mock_task_class, mock_crew_class, mock_agent_class):
        """Test full search with sample student profile"""
        # Mock profile
        mock_profile = {
            "user_id": "550e8400-e29b-41d4-a716-446655440000",
            "full_name": "John Doe",
            "country": "USA",
            "gpa": 3.8,
            "test_scores": {"SAT": 1450, "ACT": 32},
            "intended_major": "Computer Science"
        }
        
        # Mock database response
        mock_profile_response = Mock()
        mock_profile_response.data = [mock_profile]
        self.service.supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_profile_response
        
        # Mock agent and crew
        mock_agent = Mock()
        real_agent_mock = Mock()
        real_agent_mock.config = {}  # Fix for CrewAI config iteration
        real_agent_mock.tools = []   # Fix for CrewAI tools iteration
        mock_agent.get_agent.return_value = real_agent_mock
        mock_agent_class.return_value = mock_agent
        self.service.agent_wrapper = mock_agent
        
        # Mock crew kickoff result
        mock_crew_instance = Mock()
        mock_crew_instance.kickoff.return_value = '[{"university_name": "MIT", "location": "Cambridge, MA", "country": "USA", "category": "Reach", "match_score": 85}]'
        mock_crew_class.return_value = mock_crew_instance
        
        # Mock insert
        mock_insert = Mock()
        mock_execute_return = Mock()
        mock_execute_return.data = [{"id": "123"}]
        self.service.supabase.table.return_value.insert.return_value.execute.return_value = mock_execute_return
        
        preferences = {
            "preferred_countries": ["USA"],
            "budget_max": 50000
        }
        
        result = self.service.search_universities(
            "550e8400-e29b-41d4-a716-446655440000",
            preferences
        )
        
        self.assertIsNotNone(result)
        self.assertIn("report", result)
        self.assertIn("metadata", result)
        self.assertEqual(result["user_id"], "550e8400-e29b-41d4-a716-446655440000")

    def test_search_missing_profile(self):
        """Test search with missing user profile"""
        mock_response = Mock()
        mock_response.data = []
        self.service.supabase.table.return_value.select.return_value.eq.return_value.execute.return_value = mock_response
        
        with self.assertRaises(ValueError) as context:
            self.service.search_universities(
                "nonexistent-id",
                {"preferred_countries": ["USA"]}
            )
        
        self.assertIn("not found", str(context.exception).lower())


if __name__ == '__main__':
    unittest.main()
