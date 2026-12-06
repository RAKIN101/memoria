import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PERSISTENT_DATA = Path(os.environ.get("PERSISTENT_DATA", BASE_DIR))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "development-only-change-me")
    DATABASE = PERSISTENT_DATA / "instance" / "memories.db"
    UPLOAD_FOLDER = PERSISTENT_DATA / "uploads"
    ORIGINAL_FOLDER = UPLOAD_FOLDER / "originals"
    THUMBNAIL_FOLDER = UPLOAD_FOLDER / "thumbnails"
    MAX_CONTENT_LENGTH = 25 * 1024 * 1024
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("FLY_APP_NAME") is not None
