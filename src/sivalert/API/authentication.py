import os
import sqlite3
from hashlib import sha256

import dotenv

# Load environment variables from .env file
dotenv.load_dotenv()


# Database class for managing API keys
class Database:
    default_path = os.getenv("DATABASE_PATH", "src/sivalert/Database/sivalert.db")

    def __init__(self, db_path: str) -> None:
        self.__connection = sqlite3.connect(db_path)

    # Method to check if the API key exists in the database
    def get_key(self, key: str) -> bool:
        key = sha256(key.encode()).hexdigest()
        cursor: sqlite3.Cursor = self.__connection.cursor()
        cursor.execute(
            """SELECT hashed_api_key FROM apikey WHERE hashed_api_key = ?""", (key,)
        )
        row: tuple | None = cursor.fetchone()
        return (
            row is not None
        )  # Return True if the hashed API key exists, otherwise False


def check_key(key: str, db: Database | None = None) -> bool:
    if db is None:
        db = Database(
            Database.default_path
        )  # Use the default database path if no database instance is provided
    return bool(
        db.get_key(key)
    )  # Check if the API key exists in the database and return True or False
