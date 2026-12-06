from flask import Blueprint, request, jsonify, session, abort, send_file
from pathlib import Path
import secrets
from config import Config
from database import db_connection

music_bp = Blueprint("music", __name__, url_prefix="/api/music")

ALLOWED_MIME = {"audio/mpeg": ".mp3", "audio/mp4": ".m4a", "audio/wav": ".wav", "audio/x-wav": ".wav", "audio/ogg": ".ogg", "audio/flac": ".flac"}
ALLOWED_EXTENSIONS = {".mp3", ".m4a", ".wav", ".ogg", ".flac"}

def admin_required():
    return session.get("admin_authenticated") is True

@music_bp.route("", methods=["GET"])
@music_bp.route("/tracks", methods=["GET"])
def tracks():
    with db_connection() as conn:
        rows = conn.execute("SELECT id, title, artist, filename FROM tracks ORDER BY id DESC").fetchall()
    return jsonify([dict(row) for row in rows])

@music_bp.route("", methods=["POST"])
@music_bp.route("/tracks", methods=["POST"])
def upload_track():
    if not admin_required():
        return jsonify({"error": "Forbidden"}), 403
    token = request.headers.get("X-CSRF-Token")
    if not token or token != session.get("csrf_token"):
        return jsonify({"error": "Invalid CSRF token"}), 403
    file = request.files.get("audio")
    if not file or not file.filename:
        return jsonify({"error": "An audio file is required"}), 400
    extension = Path(file.filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        return jsonify({"error": "Supported formats: MP3, M4A, WAV, OGG, FLAC"}), 400
    if file.content_length and file.content_length > 50 * 1024 * 1024:
        return jsonify({"error": "Audio exceeds 50 MB limit"}), 400

    title = (request.form.get("title") or Path(file.filename).stem).strip()
    artist = (request.form.get("artist") or "").strip()
    safe_filename = secrets.token_hex(16) + extension
    music_dir = Config.UPLOAD_FOLDER / "music"
    music_dir.mkdir(parents=True, exist_ok=True)
    destination = music_dir / safe_filename
    try:
        file.save(destination)
        with db_connection() as conn:
            cursor = conn.execute("INSERT INTO tracks (title, artist, filename) VALUES (?, ?, ?)", (title, artist, safe_filename))
            conn.commit()
        return jsonify({"id": cursor.lastrowid, "title": title, "artist": artist, "filename": safe_filename}), 201
    except Exception:
        if destination.exists():
            destination.unlink()
        return jsonify({"error": "Could not save track"}), 500

@music_bp.route("/<int:track_id>", methods=["DELETE"])
def delete_track(track_id):
    if not admin_required():
        return jsonify({"error": "Forbidden"}), 403
    token = request.headers.get("X-CSRF-Token")
    if not token or token != session.get("csrf_token"):
        return jsonify({"error": "Invalid CSRF token"}), 403
    with db_connection() as conn:
        row = conn.execute("SELECT filename FROM tracks WHERE id = ?", (track_id,)).fetchone()
        if not row:
            return jsonify({"error": "Track not found"}), 404
        conn.execute("DELETE FROM tracks WHERE id = ?", (track_id,))
        conn.commit()
    path = Config.UPLOAD_FOLDER / "music" / row["filename"]
    if path.is_file():
        path.unlink()
    return jsonify({"message": "Track deleted"})

@music_bp.route("/file/<int:track_id>", methods=["GET"])
def serve_track(track_id):
    with db_connection() as conn:
        row = conn.execute("SELECT filename FROM tracks WHERE id = ?", (track_id,)).fetchone()
    if not row:
        abort(404)
    path = Config.UPLOAD_FOLDER / "music" / row["filename"]
    if not path.is_file():
        abort(404)
    return send_file(path, conditional=True)
