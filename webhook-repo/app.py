import logging
from flask import Flask
from flask_cors import CORS
from config import Config
from routes import webhook_bp, api_bp

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Enable CORS for React UI
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(webhook_bp)
    app.register_blueprint(api_bp)
    
    @app.route('/health', methods=['GET'])
    def health():
        """Health check endpoint"""
        return {"status": "healthy"}, 200
    
    logger.info("Flask application created successfully")
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
