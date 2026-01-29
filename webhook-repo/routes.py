import logging
from datetime import datetime
from typing import Tuple
from flask import Blueprint, request, jsonify
from services import db_service
from models import Event

logger = logging.getLogger(__name__)

webhook_bp = Blueprint('webhook', __name__)
api_bp = Blueprint('api', __name__)

def parse_push_event(payload: dict) -> dict:
    """
    Parse PUSH event payload
    
    Args:
        payload: GitHub push event payload
        
    Returns:
        dict: Parsed event data
    """
    try:
        author = payload.get("pusher", {}).get("name", "unknown")
        ref = payload.get("ref", "")
        to_branch = ref.replace("refs/heads/", "") if ref.startswith("refs/heads/") else ref
        request_id = payload.get("after", "")
        timestamp = datetime.utcnow().isoformat() + "Z"
        
        return {
            "request_id": request_id,
            "author": author,
            "action": "PUSH",
            "from_branch": None,
            "to_branch": to_branch,
            "timestamp": timestamp
        }
    except Exception as e:
        logger.error(f"Error parsing PUSH event: {str(e)}")
        raise

def parse_pull_request_event(payload: dict) -> dict:
    """
    Parse PULL_REQUEST event payload
    
    Args:
        payload: GitHub pull request event payload
        
    Returns:
        dict: Parsed event data
    """
    try:
        pr = payload.get("pull_request", {})
        author = pr.get("user", {}).get("login", "unknown")
        from_branch = pr.get("head", {}).get("ref", "")
        to_branch = pr.get("base", {}).get("ref", "")
        request_id = str(pr.get("id", ""))
        
        # Check if this is a merge event
        merged = pr.get("merged", False)
        action = "MERGE" if merged else "PULL_REQUEST"
        
        timestamp = datetime.utcnow().isoformat() + "Z"
        
        return {
            "request_id": request_id,
            "author": author,
            "action": action,
            "from_branch": from_branch,
            "to_branch": to_branch,
            "timestamp": timestamp
        }
    except Exception as e:
        logger.error(f"Error parsing PULL_REQUEST event: {str(e)}")
        raise

def validate_event_data(event_data: dict) -> Tuple[bool, str]:
    """
    Validate event data has all required fields
    
    Args:
        event_data: Event data dictionary
        
    Returns:
        tuple: (is_valid, error_message)
    """
    required_fields = ["request_id", "author", "action", "to_branch", "timestamp"]
    
    for field in required_fields:
        if field not in event_data or event_data[field] is None:
            return False, f"Missing required field: {field}"
    
    if event_data["action"] not in ["PUSH", "PULL_REQUEST", "MERGE"]:
        return False, f"Invalid action: {event_data['action']}"
    
    return True, ""

@webhook_bp.route('/webhook', methods=['POST'])
def webhook():
    """
    GitHub webhook endpoint
    
    Receives webhook events from GitHub and stores them in MongoDB
    """
    try:
        # Check content type
        if not request.is_json:
            logger.warning("Received non-JSON request")
            return jsonify({"error": "Content-Type must be application/json"}), 400
        
        payload = request.get_json()
        if not payload:
            logger.warning("Received empty payload")
            return jsonify({"error": "Empty payload"}), 400
        
        # Get event type from GitHub headers
        event_type = request.headers.get('X-GitHub-Event', '')
        logger.info(f"Received GitHub event: {event_type}")
        
        # Parse payload based on event type
        event_data = None
        
        if event_type == 'push':
            event_data = parse_push_event(payload)
        elif event_type == 'pull_request':
            event_data = parse_pull_request_event(payload)
        else:
            logger.warning(f"Unsupported event type: {event_type}")
            return jsonify({"error": f"Unsupported event type: {event_type}"}), 400
        
        # Validate event data
        is_valid, error_msg = validate_event_data(event_data)
        if not is_valid:
            logger.warning(f"Validation failed: {error_msg}")
            return jsonify({"error": error_msg}), 400
        
        # Log event details
        logger.info(
            f"Event parsed - Action: {event_data['action']}, "
            f"Author: {event_data['author']}, "
            f"To Branch: {event_data['to_branch']}"
        )
        
        # Store in MongoDB
        success = db_service.insert_event(event_data)
        if not success:
            logger.error("Failed to insert event into MongoDB")
            return jsonify({"error": "Failed to store event"}), 500
        
        return jsonify({"message": "Event stored successfully", "event": event_data}), 200
        
    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@api_bp.route('/events', methods=['GET'])
def get_events():
    """
    Get latest events from MongoDB
    
    Query params:
        limit: Maximum number of events to return (default: 10)
    """
    try:
        limit = request.args.get('limit', 10, type=int)
        if limit < 1 or limit > 100:
            limit = 10
        
        events = db_service.get_latest_events(limit=limit)
        return jsonify(events), 200
        
    except Exception as e:
        logger.error(f"Error retrieving events: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500
