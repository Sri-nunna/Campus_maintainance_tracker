
from flask import Flask
from flask_cors import CORS


# Function to create the Flask application
def create_app():

    app = Flask(__name__)

    # Enable communication with the frontend
    CORS(app)

    # Import API routes
    from app.routes.create_request import create_request_bp
    from app.routes.get_requests import get_requests_bp
    from app.routes.update_status import update_status_bp

    # Register API routes
    app.register_blueprint(create_request_bp)
    app.register_blueprint(get_requests_bp)
    app.register_blueprint(update_status_bp)

    return app
