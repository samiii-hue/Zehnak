import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash
# Database file location
DATABASE = Path(__file__).with_name("zehnak.db")


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS game_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            attempts INTEGER NOT NULL,
            mistakes INTEGER NOT NULL,
            completed_levels INTEGER NOT NULL,
            duration_seconds INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS parent_password (
            id INTEGER PRIMARY KEY,
            password_hash TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_game(game_name, score, attempts, mistakes,
              completed_levels, duration_seconds):

    connection = get_connection()

    connection.execute("""
        INSERT INTO game_results (
            game_name,
            score,
            attempts,
            mistakes,
            completed_levels,
            duration_seconds
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        game_name,
        score,
        attempts,
        mistakes,
        completed_levels,
        duration_seconds
    ))

    connection.commit()
    connection.close()


def get_game_results():
    connection = get_connection()

    results = connection.execute("""
        SELECT * FROM game_results
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()
    return results

def has_parent_password():

    connection = get_connection()

    result = connection.execute(
        "SELECT id FROM parent_password WHERE id = 1"
    ).fetchone()

    connection.close()

    return result is not None


def set_parent_password(password):

    password_hash = generate_password_hash(password)

    connection = get_connection()

    connection.execute("""
        INSERT OR REPLACE INTO parent_password
        (id, password_hash)
        VALUES (1, ?)
    """, (password_hash,))

    connection.commit()
    connection.close()


def check_parent_password(password):

    connection = get_connection()

    result = connection.execute(
        "SELECT password_hash FROM parent_password WHERE id = 1"
    ).fetchone()

    connection.close()

    if result is None:
        return False

    return check_password_hash(
        result["password_hash"],
        password
    )
