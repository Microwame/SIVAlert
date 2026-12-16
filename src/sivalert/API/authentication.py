import sqlite3
from functools import wraps
from hashlib import sha256


# Database class for managing API keys
class Database:
    def __init__(self, db_path: str) -> None:
        self.__connection = sqlite3.connect(db_path)
        
    # Method to check if the API key exists in the database
    def get_key(self, key: str) -> bool:
        key = sha256(
            key.encode()
        ).hexdigest()
        cursor: sqlite3.Cursor = self.__connection.cursor()
        cursor.execute(
            """SELECT hashed_api_key FROM apikey WHERE hashed_api_key = ?""",
            (key,)
        )
        row: tuple | None = cursor.fetchone()
        return row is not None # Return True if the hashed API key exists, otherwise False

def check_key(key: str, db: Database = Database("src/sivalert/Database/sivalert.db")) -> bool:
    if db.get_key(key):
        return True
    else:
        return False