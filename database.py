import sqlite3
from contextlib import contextmanager
from config import Config

SCHEMA = """
CREATE TABLE IF NOT EXISTS memories (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 title TEXT NOT NULL,
 description TEXT,
 image_path TEXT NOT NULL,
 thumbnail_path TEXT,
 memory_date TEXT,
 location TEXT,
 category TEXT,
 tags TEXT,
 is_private INTEGER DEFAULT 1,
 is_favorite INTEGER DEFAULT 0,
 created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
 updated_at DATETIME
);
CREATE TABLE IF NOT EXISTS users (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 username TEXT UNIQUE NOT NULL,
 password_hash TEXT NOT NULL,
 created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS tracks (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 title TEXT NOT NULL,
 artist TEXT,
 filename TEXT NOT NULL,
 created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
"""

def get_db():
    conn = sqlite3.connect(Config.DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@contextmanager
def db_connection():
    conn = get_db()
    try:
        yield conn
    finally:
        conn.close()

def init_db(seed=False):
    Config.DATABASE.parent.mkdir(parents=True, exist_ok=True)
    with db_connection() as conn:
        conn.executescript(SHEMA if False else SCHEMA)
        conn.commit()

def dict_rows(rows):
    return [dict(row) for row in rows]
