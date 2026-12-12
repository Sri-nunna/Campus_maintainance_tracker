
from flask import Flask, send_from_directory
from flask_cors import CORS
from app import create_app
import os


# Create Flask application
app = create_app()

# Enable frontend-backend communication
CORS(app)


# Serve frontend HTML page
@app.route("/")
def home():
    frontend_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "frontend"
    )

    return send_from_directory(frontend_path, "index.html")


# Serve frontend CSS and JavaScript files
@app.route("/<path:filename>")
def frontend_files(filename):
    frontend_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "frontend"
    )

    return send_from_directory(frontend_path, filename)


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
