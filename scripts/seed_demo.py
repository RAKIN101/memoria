import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from database import init_db, db_connection
init_db()
with db_connection() as conn:
    count = conn.execute("SELECT COUNT(*) FROM memories").fetchone()[0]
    if count == 0:
        conn.execute("INSERT INTO memories (title, description, image_path, thumbnail_path, memory_date, location, category, tags, is_private) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                     ("A moment in time", "A beginning for MEMORIA. Replace this demo with a photograph of your own.", "", "", "2026-01-01", "The beginning", "Special Moments", "memory,beginning", 0))
        conn.commit()
print("Demo record initialized.")
