
import os

# MySQL database configuration
DB_CONFIG = {
    "host": "localhost",
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", "Sri@1234"),
    "database": "campus_maintenance"
}
