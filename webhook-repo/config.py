import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration"""
    MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
    DATABASE_NAME = os.getenv('DATABASE_NAME', 'github_webhooks')
    COLLECTION_NAME = os.getenv('COLLECTION_NAME', 'events')
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    
    # Optional: GitHub webhook secret for signature validation
    GITHUB_WEBHOOK_SECRET = os.getenv('GITHUB_WEBHOOK_SECRET', None)
