import unittest
from unittest.mock import patch, MagicMock
from flask import Flask
from routes import webhook_bp, api_bp, parse_push_event, parse_pull_request_event, validate_event_data

class TestRoutes(unittest.TestCase):
    """Test cases for webhook routes"""
    
    def setUp(self):
        """Set up test client"""
        self.app = Flask(__name__)
        self.app.config['TESTING'] = True
        self.app.register_blueprint(webhook_bp)
        self.app.register_blueprint(api_bp)
        self.client = self.app.test_client()
    
    def test_parse_push_event(self):
        """Test parsing PUSH event payload"""
        payload = {
            "pusher": {"name": "Travis"},
            "ref": "refs/heads/staging",
            "after": "abc123def456"
        }
        result = parse_push_event(payload)
        
        self.assertEqual(result["author"], "Travis")
        self.assertEqual(result["action"], "PUSH")
        self.assertEqual(result["to_branch"], "staging")
        self.assertEqual(result["from_branch"], None)
        self.assertEqual(result["request_id"], "abc123def456")
        self.assertIn("timestamp", result)
    
    def test_parse_pull_request_event(self):
        """Test parsing PULL_REQUEST event payload"""
        payload = {
            "pull_request": {
                "id": 12345,
                "user": {"login": "Travis"},
                "head": {"ref": "staging"},
                "base": {"ref": "master"},
                "merged": False
            }
        }
        result = parse_pull_request_event(payload)
        
        self.assertEqual(result["author"], "Travis")
        self.assertEqual(result["action"], "PULL_REQUEST")
        self.assertEqual(result["from_branch"], "staging")
        self.assertEqual(result["to_branch"], "master")
        self.assertEqual(result["request_id"], "12345")
    
    def test_parse_merge_event(self):
        """Test parsing MERGE event payload"""
        payload = {
            "pull_request": {
                "id": 12345,
                "user": {"login": "Travis"},
                "head": {"ref": "dev"},
                "base": {"ref": "master"},
                "merged": True
            }
        }
        result = parse_pull_request_event(payload)
        
        self.assertEqual(result["author"], "Travis")
        self.assertEqual(result["action"], "MERGE")
        self.assertEqual(result["from_branch"], "dev")
        self.assertEqual(result["to_branch"], "master")
    
    def test_validate_event_data_valid(self):
        """Test validation of valid event data"""
        event_data = {
            "request_id": "123",
            "author": "Travis",
            "action": "PUSH",
            "to_branch": "staging",
            "timestamp": "2021-04-01T21:30:00Z"
        }
        is_valid, error_msg = validate_event_data(event_data)
        self.assertTrue(is_valid)
        self.assertEqual(error_msg, "")
    
    def test_validate_event_data_missing_field(self):
        """Test validation fails for missing fields"""
        event_data = {
            "request_id": "123",
            "author": "Travis",
            # Missing action
            "to_branch": "staging",
            "timestamp": "2021-04-01T21:30:00Z"
        }
        is_valid, error_msg = validate_event_data(event_data)
        self.assertFalse(is_valid)
        self.assertIn("Missing required field", error_msg)
    
    def test_validate_event_data_invalid_action(self):
        """Test validation fails for invalid action"""
        event_data = {
            "request_id": "123",
            "author": "Travis",
            "action": "INVALID",
            "to_branch": "staging",
            "timestamp": "2021-04-01T21:30:00Z"
        }
        is_valid, error_msg = validate_event_data(event_data)
        self.assertFalse(is_valid)
        self.assertIn("Invalid action", error_msg)
    
    @patch('routes.db_service')
    def test_webhook_push_event(self, mock_db_service):
        """Test webhook endpoint with PUSH event"""
        mock_db_service.insert_event.return_value = True
        
        payload = {
            "pusher": {"name": "Travis"},
            "ref": "refs/heads/staging",
            "after": "abc123"
        }
        
        response = self.client.post(
            '/webhook',
            json=payload,
            headers={'X-GitHub-Event': 'push', 'Content-Type': 'application/json'}
        )
        
        self.assertEqual(response.status_code, 200)
        mock_db_service.insert_event.assert_called_once()
    
    @patch('routes.db_service')
    def test_webhook_pull_request_event(self, mock_db_service):
        """Test webhook endpoint with PULL_REQUEST event"""
        mock_db_service.insert_event.return_value = True
        
        payload = {
            "pull_request": {
                "id": 12345,
                "user": {"login": "Travis"},
                "head": {"ref": "staging"},
                "base": {"ref": "master"},
                "merged": False
            }
        }
        
        response = self.client.post(
            '/webhook',
            json=payload,
            headers={'X-GitHub-Event': 'pull_request', 'Content-Type': 'application/json'}
        )
        
        self.assertEqual(response.status_code, 200)
        mock_db_service.insert_event.assert_called_once()
    
    def test_webhook_unsupported_event(self):
        """Test webhook endpoint rejects unsupported events"""
        response = self.client.post(
            '/webhook',
            json={},
            headers={'X-GitHub-Event': 'issues', 'Content-Type': 'application/json'}
        )
        
        self.assertEqual(response.status_code, 400)
    
    def test_webhook_non_json(self):
        """Test webhook endpoint rejects non-JSON requests"""
        response = self.client.post(
            '/webhook',
            data="not json",
            headers={'Content-Type': 'text/plain'}
        )
        
        self.assertEqual(response.status_code, 400)
    
    @patch('routes.db_service')
    def test_get_events(self, mock_db_service):
        """Test GET /events endpoint"""
        mock_events = [
            {
                "author": "Travis",
                "action": "PUSH",
                "from_branch": None,
                "to_branch": "staging",
                "timestamp": "2021-04-01T21:30:00Z"
            }
        ]
        mock_db_service.get_latest_events.return_value = mock_events
        
        response = self.client.get('/events')
        
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["author"], "Travis")
        mock_db_service.get_latest_events.assert_called_once_with(limit=10)

if __name__ == '__main__':
    unittest.main()
