import os
import secrets
from dotenv import load_dotenv
from flask import Flask, session
from werkzeug.security import generate_password_hash
from config import Config
from database import init_db, db_connection
from routes import register_routes

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", Config.SECRET_KEY)

@app.before_request
def ensure_csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(32)

@app.context_processor
def inject_csrf():
    return {"csrf_token": session.get("csrf_token", "")}

@app.after_request
def no_cache_private(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    return response

init_db()
for folder in (Config.ORIGINAL_FOLDER, Config.THUMBNAIL_FOLDER):
    folder.mkdir(parents=True, exist_ok=True)

register_routes(app)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=True)
