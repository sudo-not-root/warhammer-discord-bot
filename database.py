from pathlib import Path
import sqlite3


DATABASE_PATH = Path("data") / "characters.db"


def create_connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection
