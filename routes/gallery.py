from flask import Blueprint, render_template, send_file, abort, session
from pathlib import Path
from config import Config
from database import db_connection

gallery_bp = Blueprint("gallery", __name__)

@gallery_bp.route("/")
def index():
    return render_template("index.html")

@gallery_bp.route("/media/<path:filename>")
def media(filename):
    safe_name = Path(filename).name
    with db_connection() as conn:
        row = conn.execute("SELECT image_path, thumbnail_path, is_private FROM memories WHERE image_path LIKE ? OR thumbnail_path LIKE ?", ("%/" + safe_name, "%/" + safe_name)).fetchone()
    if not row:
        abort(404)
    if row["is_private"] and not session.get("admin_authenticated"):
        abort(403)
    base = Config.UPLOAD_FOLDER
    candidate = base / filename
    if not candidate.is_file():
        candidate = base / ("thumbnails" if "thumb-" in filename else "originals") / safe_name
    if not candidate.is_file():
        abort(404)
    return send_file(candidate, conditional=True)
