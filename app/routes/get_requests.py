
from flask import Blueprint, request, jsonify
from app.database import get_db_connection
import mysql.connector


# Create Blueprint for GET API
get_requests_bp = Blueprint("get_requests", __name__)

# Allowed statuses
VALID_STATUSES = ["open", "in_progress", "resolved"]


# API to retrieve all requests or filter by status
@get_requests_bp.route("/requests", methods=["GET"])
def get_requests():

    # Get optional status from query parameters
    status = request.args.get("status")

    # Validate status if provided
    if status is not None and status not in VALID_STATUSES:
        return jsonify({
            "error": "Invalid status. Allowed statuses are open, in_progress, and resolved"
        }), 400

    connection = None
    cursor = None

    try:
        # Connect to MySQL
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Retrieve requests based on status
        if status:
            query = """
                SELECT request_id, location, description, status
                FROM maintenance_requests
                WHERE status = %s
                ORDER BY request_id
            """
            cursor.execute(query, (status,))

        else:
            query = """
                SELECT request_id, location, description, status
                FROM maintenance_requests
                ORDER BY request_id
            """
            cursor.execute(query)

        requests = cursor.fetchall()

        return jsonify(requests), 200

    except mysql.connector.Error as error:
        print("Database error:", error)

        return jsonify({
            "error": "Unable to retrieve maintenance requests"
        }), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
