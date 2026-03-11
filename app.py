from flask import Flask, jsonify, send_from_directory, render_template
from flask_cors import CORS
import os
from config import config
from database.db import init_db
from routes.detection import detection_bp
from routes.history import history_bp

def create_app(config_name='development'):
    """Application factory"""
    # Serve frontend static files from the `frontend/` directory at the URL path `/frontend`
    app = Flask(__name__, static_folder='frontend', static_url_path='/frontend', template_folder='frontend')
    
    # Load configuration
    app.config.from_object(config[config_name])

    if not app.config.get('TESTING') and not app.config.get('SQLALCHEMY_DATABASE_URI'):
        raise RuntimeError(
            'NEON_DATABASE_URL (or DATABASE_URL) is not set. '
            'Add your Neon connection string before starting the app.'
        )
    
    # Initialize extensions
    init_db(app)
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(detection_bp)
    app.register_blueprint(history_bp)
    
    # Health check endpoint
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({"status": "healthy"}), 200
    
    # Root endpoint - API Landing Page
    @app.route('/', methods=['GET'])
    def root():
        return render_template('api-landing.html')
    
    # Serve frontend index when requesting /frontend or /frontend/
    @app.route('/frontend')
    @app.route('/frontend/')
    def frontend_index():
        return send_from_directory(app.static_folder, 'index.html')

    return app

if __name__ == '__main__':
    app = create_app(os.environ.get('FLASK_ENV', 'development'))
    app.run(debug=True, host='0.0.0.0', port=5000)
