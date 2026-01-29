import logging
from typing import Optional, List, Dict, Any
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from config import Config

logger = logging.getLogger(__name__)

class MongoDBService:
    """Service for MongoDB operations"""
    
    def __init__(self):
        self.client = MongoClient(Config.MONGODB_URI)
        self.db = self.client[Config.DATABASE_NAME]
        self.collection = self.db[Config.COLLECTION_NAME]
        logger.info(f"Connected to MongoDB: {Config.DATABASE_NAME}")
    
    def insert_event(self, event_dict: Dict[str, Any]) -> bool:
        """
        Insert event into MongoDB
        
        Args:
            event_dict: Event dictionary with required fields
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            result = self.collection.insert_one(event_dict)
            logger.info(f"Event inserted successfully with ID: {result.inserted_id}")
            return True
        except PyMongoError as e:
            logger.error(f"Failed to insert event: {str(e)}")
            return False
    
    def get_latest_events(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get latest events from MongoDB, sorted by timestamp descending
        
        Args:
            limit: Maximum number of events to return
            
        Returns:
            List of event dictionaries
        """
        try:
            events = self.collection.find().sort("timestamp", -1).limit(limit)
            result = []
            for event in events:
                # Convert ObjectId to string and exclude it from API response
                event_dict = {
                    "author": event.get("author"),
                    "action": event.get("action"),
                    "from_branch": event.get("from_branch"),
                    "to_branch": event.get("to_branch"),
                    "timestamp": event.get("timestamp")
                }
                result.append(event_dict)
            logger.info(f"Retrieved {len(result)} events")
            return result
        except PyMongoError as e:
            logger.error(f"Failed to retrieve events: {str(e)}")
            return []

# Global service instance
db_service = MongoDBService()
