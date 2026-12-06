import getpass
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from werkzeug.security import generate_password_hash
from database import init_db, db_connection

init_db()
username = input("Admin username: ").strip()
password = getpass.getpass("Password: ")
confirm = getpass.getpass("Confirm password: ")
if not username or password != confirm or len(password) < 8:
    raise SystemExit("Username is required and passwords must match with at least 8 characters.")
with db_connection() as conn:
    existing = conn.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
    password_hash = generate_password_hash(password)
    if existing:
        conn.execute("UPDATE users SET password_hash = ? WHERE id = ?", (password_hash, existing["id"]))
    else:
        conn.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
    conn.commit()
print("Administrator account created.")
