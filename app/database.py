
import mysql.connector
from app.config import DB_CONFIG


# Function to connect to MySQL database
def get_db_connection():
    connection = mysql.connector.connect(**DB_CONFIG)
    return connection
