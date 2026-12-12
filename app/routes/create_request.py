
from flask import Blueprint, request, jsonify
from app.database import get_db_connection
import mysql.connector


# Create Blueprint for POST API
create_request_bp = Blueprint("create_request", __name__)


# API to create a new maintenance request
@create_request_bp.route("/requests", methods=["POST"])
def create_request():

    # Check whether the request contains JSON
    if not request.is_json:
        return jsonify({
            "error": "Request must contain JSON data"
        }), 400

    data = request.get_json(silent=True)

    # Check whether JSON is valid
    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON data"
        }), 400

    # Get location and description
    location = data.get("location")
    description = data.get("description")

    # Validate required fields
    if not isinstance(location, str) or not isinstance(description, str):
        return jsonify({
            "error": "Location and description must be text"
        }), 400

    location = location.strip()
    description = description.strip()

    if not location or not description:
        return jsonify({
            "error": "Location and description cannot be empty"
        }), 400

    # Check maximum character limits
    if len(location) > 100 or len(description) > 255:
        return jsonify({
            "error": "Location must be at most 100 characters and description at most 255 characters"
        }), 400

    connection = None
    cursor = None

    try:
        # Connect to MySQL
        connection = get_db_connection()
        cursor = connection.cursor()

        # Insert maintenance request
        query = """
            INSERT INTO maintenance_requests (location, description)
            VALUES (%s, %s)
        """

        cursor.execute(query, (location, description))
        connection.commit()

        # Get automatically generated request ID
        request_id = cursor.lastrowid

        return jsonify({
            "request_id": request_id,
            "location": location,
            "description": description,
            "status": "open"
        }), 201

    except mysql.connector.Error as error:
        print("Database error:", error)

        return jsonify({
            "error": "Unable to save maintenance request"
        }), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
