import unittest
from unittest.mock import patch, MagicMock, Mock
from pymongo.errors import PyMongoError
from services import MongoDBService

class TestMongoDBService(unittest.TestCase):
    """Test cases for MongoDB service"""
    
    def setUp(self):
        """Set up test mocks"""
        with patch('services.MongoClient') as mock_client:
            self.mock_client = mock_client
            self.mock_db = MagicMock()
            self.mock_collection = MagicMock()
            self.mock_client.return_value.__getitem__.return_value = self.mock_db
            self.mock_db.__getitem__.return_value = self.mock_collection
            
            self.service = MongoDBService()
    
    def test_insert_event_success(self):
        """Test successful event insertion"""
        self.mock_collection.insert_one.return_value = Mock(inserted_id="test_id")
        
        event_dict = {
            "request_id": "123",
            "author": "Travis",
            "action": "PUSH",
            "to_branch": "staging",
            "timestamp": "2021-04-01T21:30:00Z"
        }
        
        result = self.service.insert_event(event_dict)
        
        self.assertTrue(result)
        self.mock_collection.insert_one.assert_called_once_with(event_dict)
    
    def test_insert_event_failure(self):
        """Test event insertion failure"""
        self.mock_collection.insert_one.side_effect = PyMongoError("Database error")
        
        event_dict = {
            "request_id": "123",
            "author": "Travis",
            "action": "PUSH",
            "to_branch": "staging",
            "timestamp": "2021-04-01T21:30:00Z"
        }
        
        result = self.service.insert_event(event_dict)
        
        self.assertFalse(result)
    
    def test_get_latest_events_success(self):
        """Test successful event retrieval"""
        mock_events = [
            {
                "_id": "id1",
                "author": "Travis",
                "action": "PUSH",
                "from_branch": None,
                "to_branch": "staging",
                "timestamp": "2021-04-01T21:30:00Z"
            },
            {
                "_id": "id2",
                "author": "Alice",
                "action": "PULL_REQUEST",
                "from_branch": "dev",
                "to_branch": "master",
                "timestamp": "2021-04-01T20:00:00Z"
            }
        ]
        
        self.mock_collection.find.return_value.sort.return_value.limit.return_value = mock_events
        
        result = self.service.get_latest_events(limit=10)
        
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["author"], "Travis")
        self.assertEqual(result[1]["author"], "Alice")
        # Verify _id is excluded
        self.assertNotIn("_id", result[0])
        self.assertNotIn("_id", result[1])
    
    def test_get_latest_events_failure(self):
        """Test event retrieval failure"""
        self.mock_collection.find.side_effect = PyMongoError("Database error")
        
        result = self.service.get_latest_events(limit=10)
        
        self.assertEqual(result, [])

if __name__ == '__main__':
    unittest.main()
