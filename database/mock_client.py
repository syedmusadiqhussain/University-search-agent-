import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional

class MockResponse:
    def __init__(self, data: List[Dict[str, Any]]):
        self.data = data

class MockBuilder:
    def __init__(self, table_name: str, data_store: Dict[str, List[Dict[str, Any]]]):
        self.table_name = table_name
        self.data_store = data_store
        self.query_result = []
        self.is_insert = False
        self.insert_data = None

    def select(self, columns: str = "*"):
        # For mock, we always select all columns for simplicity
        self.query_result = self.data_store.get(self.table_name, [])
        return self

    def insert(self, data: Dict[str, Any]):
        self.is_insert = True
        self.insert_data = data
        return self

    def eq(self, column: str, value: Any):
        if not self.is_insert:
            self.query_result = [row for row in self.query_result if row.get(column) == value]
        return self

    def order(self, column: str, desc: bool = False):
        if not self.is_insert:
            self.query_result.sort(key=lambda x: x.get(column, ""), reverse=desc)
        return self

    def limit(self, count: int):
        if not self.is_insert:
            self.query_result = self.query_result[:count]
        return self

    def execute(self):
        if self.is_insert:
            # Simulate insert
            new_row = self.insert_data.copy()
            if "id" not in new_row:
                new_row["id"] = str(uuid.uuid4())
            if "created_at" not in new_row:
                new_row["created_at"] = datetime.utcnow().isoformat()
            
            if self.table_name not in self.data_store:
                self.data_store[self.table_name] = []
            self.data_store[self.table_name].append(new_row)
            return MockResponse([new_row])
        
        return MockResponse(self.query_result)

class MockSupabaseClient:
    def __init__(self):
        self.data_store = {
            "user_profile": [
                {
                    "user_id": "550e8400-e29b-41d4-a716-446655440000",
                    "full_name": "John Doe (Mock)",
                    "country": "USA",
                    "gpa": 3.8,
                    "test_scores": {"SAT": 1450, "ACT": 32},
                    "intended_major": "Computer Science"
                }
            ],
            "university_results": []
        }

    def table(self, table_name: str):
        return MockBuilder(table_name, self.data_store)
