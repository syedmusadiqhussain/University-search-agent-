# -*- coding: utf-8 -*-
"""
Unit tests for Mock Data
Verifies that the static dataset is valid and complete.
"""

import unittest
from utils.mock_data import MOCK_UNIVERSITIES

class TestMockData(unittest.TestCase):
    """Test suite for mock university data"""

    def test_data_is_list(self):
        """Verify MOCK_UNIVERSITIES is a list"""
        self.assertIsInstance(MOCK_UNIVERSITIES, list)

    def test_data_not_empty(self):
        """Verify we have at least one university"""
        self.assertGreater(len(MOCK_UNIVERSITIES), 0)

    def test_required_fields(self):
        """Verify all entries have required fields"""
        required_fields = [
            "name", "location", "country", "acceptance_rate", 
            "tuition_usd", "qs_world_rank", "programs"
        ]
        for uni in MOCK_UNIVERSITIES:
            for field in required_fields:
                self.assertIn(field, uni, f"Missing {field} in {uni.get('name', 'Unknown')}")

    def test_data_types(self):
        """Verify field data types"""
        for uni in MOCK_UNIVERSITIES:
            self.assertIsInstance(uni["name"], str)
            self.assertIsInstance(uni["acceptance_rate"], (int, float))
            self.assertIsInstance(uni["tuition_usd"], (int, float))
            self.assertIsInstance(uni["programs"], list)

    def test_programs_not_empty(self):
        """Verify every university has at least one program"""
        for uni in MOCK_UNIVERSITIES:
            self.assertGreater(len(uni["programs"]), 0)
