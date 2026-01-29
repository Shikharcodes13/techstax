from datetime import datetime
from typing import Optional, Dict, Any

class Event:
    """Event model for GitHub webhook events"""
    
    def __init__(
        self,
        request_id: str,
        author: str,
        action: str,
        from_branch: Optional[str],
        to_branch: str,
        timestamp: str
    ):
        self.request_id = request_id
        self.author = author
        self.action = action
        self.from_branch = from_branch
        self.to_branch = to_branch
        self.timestamp = timestamp
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert event to dictionary for MongoDB storage"""
        return {
            "request_id": self.request_id,
            "author": self.author,
            "action": self.action,
            "from_branch": self.from_branch,
            "to_branch": self.to_branch,
            "timestamp": self.timestamp
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Event':
        """Create Event from dictionary"""
        return cls(
            request_id=data.get("request_id"),
            author=data.get("author"),
            action=data.get("action"),
            from_branch=data.get("from_branch"),
            to_branch=data.get("to_branch"),
            timestamp=data.get("timestamp")
        )
    
    def to_api_dict(self) -> Dict[str, Any]:
        """Convert event to API response format (excludes _id and request_id)"""
        return {
            "author": self.author,
            "action": self.action,
            "from_branch": self.from_branch,
            "to_branch": self.to_branch,
            "timestamp": self.timestamp
        }
