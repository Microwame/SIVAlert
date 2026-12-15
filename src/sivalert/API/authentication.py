import sqlite3
from functools import wraps
from hashlib import sha256


# Database class for managing API keys
class Database:
    def __init__(self, db_path: str) -> None:
        self.__connection = sqlite3.connect(db_path)
        
    # Method to check if the hashed API key exists in the database
    def get_key(self, hashedpasswd: str) -> bool:
        cursor: sqlite3.Cursor = self.__connection.cursor()
        cursor.execute("""SELECT hashed_api_key FROM keys WHERE hashed_api_key = ?""", (hashedpasswd,))
        row: tuple | None = cursor.fetchone()
        self.__connection.close()
        return row is not None # Return True if the hashed API key exists, otherwise False