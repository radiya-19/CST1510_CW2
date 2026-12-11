import sqlite3
from pathlib import Path

def connect_database(db_path=None):
    """Connect to the specified SQLite database."""

    if db_path is None:
        db_path = Path(__file__).resolve().parent.parent / "database.db"

    connection = sqlite3.connect(str(db_path))
    connection.row_factory = sqlite3.Row

    return connection
