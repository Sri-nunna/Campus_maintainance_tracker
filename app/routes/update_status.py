
from flask import Blueprint, request, jsonify
from app.database import get_db_connection
import mysql.connector


# Create Blueprint for PATCH API
update_status_bp = Blueprint("update_status", __name__)

# Allowed statuses
VALID_STATUSES = ["open", "in_progress", "resolved"]


# API to update maintenance request status
@update_status_bp.route("/requests/<int:request_id>/status", methods=["PATCH"])
def update_request_status(request_id):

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

    status = data.get("status")

    # Validate status
    if not isinstance(status, str) or status not in VALID_STATUSES:
        return jsonify({
            "error": "Invalid status. Allowed statuses are open, in_progress, and resolved"
        }), 400

    connection = None
    cursor = None

    try:
        # Connect to MySQL
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Check whether request ID exists
        cursor.execute(
            """
            SELECT request_id, location, description, status
            FROM maintenance_requests
            WHERE request_id = %s
            """,
            (request_id,)
        )

        existing_request = cursor.fetchone()

        if existing_request is None:
            return jsonify({
                "error": "Maintenance request not found"
            }), 404

        # Update only the status
        cursor.execute(
            """
            UPDATE maintenance_requests
            SET status = %s
            WHERE request_id = %s
            """,
            (status, request_id)
        )

        connection.commit()

        # Retrieve the updated record
        cursor.execute(
            """
            SELECT request_id, location, description, status
            FROM maintenance_requests
            WHERE request_id = %s
            """,
            (request_id,)
        )

        updated_request = cursor.fetchone()

        return jsonify(updated_request), 200

    except mysql.connector.Error as error:
        print("Database error:", error)

        return jsonify({
            "error": "Unable to update maintenance request"
        }), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
