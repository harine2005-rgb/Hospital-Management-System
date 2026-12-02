import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "hospital_management.db"


# =====================================
# DATABASE CONNECTION
# =====================================

def get_connection():

    try:
        connection = sqlite3.connect(DATABASE_PATH)

        connection.row_factory = sqlite3.Row

        # Enable foreign key checking
        connection.execute("PRAGMA foreign_keys = ON")

        print("Database connected successfully!")

        return connection

    except sqlite3.Error as e:

        print("Database connection failed:", e)

        return None


# =====================================
# TEST DATABASE CONNECTION
# =====================================

if __name__ == "__main__":

    connection = get_connection()

    if connection:

        print("Hospital Management System Database Ready!")

        connection.close()