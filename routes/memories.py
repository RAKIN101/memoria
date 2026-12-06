from flask import Blueprint, request, jsonify, session, abort
from secrets import compare_digest
from database import db_connection
from services.memory_service import authorized_memories
from services.image_service import process_upload
from config import Config
from pathlib import Path

memories_bp = Blueprint("memories", __name__, url_prefix="/api")

def admin_required():
    return session.get("admin_authenticated") is True

def csrf_required():
    token = request.headers.get("X-CSRF-Token") or request.form.get("csrf_token")
    return bool(token and compare_digest(token, session.get("csrf_token", "")))

@memories_bp.route("/memories", methods=["GET"])
def list_memories():
    items = authorized_memories(request, admin_required())
    return jsonify(items)

@memories_bp.route("/memories/<int:memory_id>", methods=["GET"])
def get_memory(memory_id):
    with db_connection() as conn:
        row = conn.execute("SELECT * FROM memories WHERE id = ?", (memory_id,)).fetchone()
    if not row:
        return jsonify({"error": "Memory not found"}), 404
    if row["is_private"] and not admin_required():
        return jsonify({"error": "Forbidden"}), 403
    item = dict(row)
    item["tags"] = [tag.strip() for tag in (item.get("tags") or "").split(",") if tag.strip()]
    return jsonify(item)

@memories_bp.route("/memories", methods=["POST"])
def create_memory():
    if not admin_required(): return jsonify({"error": "Forbidden"}), 403
    if not csrf_required(): return jsonify({"error": "Invalid CSRF token"}), 403
    file = request.files.get("image")
    if not file: return jsonify({"error": "An image file is required"}), 400
    if file.content_length and file.content_length > Config.MAX_CONTENT_LENGTH:
        return jsonify({"error": "Image exceeds 25 MB limit"}), 400
    try:
        original, thumb = process_upload(file, Config.ORIGINAL_FOLDER, Config.THUMBNAIL_FOLDER)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    data = request.form
    try:
        with db_connection() as conn:
            cursor = conn.execute("""INSERT INTO memories
            (title, description, image_path, thumbnail_path, memory_date, location, category, tags, is_private, is_favorite)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", (
                data.get("title", "Untitled").strip() or "Untitled",
                data.get("description", ""), original, thumb, data.get("memory_date") or None,
                data.get("location", ""), data.get("category", ""), data.get("tags", ""),
                1 if data.get("is_private", "1") in ("1", "on", "true") else 0,
                1 if data.get("is_favorite") in ("1", "on", "true") else 0))
            conn.commit()
            return jsonify({"id": cursor.lastrowid, "message": "Memory created"}), 201
    except Exception:
        for rel in (original, thumb):
            path = Config.UPLOAD_FOLDER / rel
            if path.exists(): path.unlink()
        return jsonify({"error": "Could not save memory"}), 500

@memories_bp.route("/memories/<int:memory_id>", methods=["PUT", "DELETE"])
def modify_memory(memory_id):
    if not admin_required(): return jsonify({"error": "Forbidden"}), 403
    if not csrf_required(): return jsonify({"error": "Invalid CSRF token"}), 403
    with db_connection() as conn:
        row = conn.execute("SELECT * FROM memories WHERE id = ?", (memory_id,)).fetchone()
        if not row:
            return jsonify({"error": "Memory not found"}), 404
        if request.method == "DELETE":
            conn.execute("DELETE FROM memories WHERE id = ?", (memory_id,))
            conn.commit()
            for rel in (row["image_path"], row["thumbnail_path"]):
                if rel:
                    path = Config.UPLOAD_FOLDER / rel
                    if path.exists(): path.unlink()
            return jsonify({"message": "Memory deleted"})
        data = request.get_json(silent=True) or {}
        conn.execute("""UPDATE memories SET title=?, description=?, memory_date=?, location=?, category=?, tags=?,
        is_private=?, is_favorite=?, updated_at=CURRENT_TIMESTAMP WHERE id=?""", (
            data.get("title", row["title"]), data.get("description", row["description"]),
            data.get("memory_date") or None, data.get("location", row["location"]),
            data.get("category", row["category"]), data.get("tags", row["tags"]),
            int(bool(data.get("is_private", bool(row["is_private"])))),
            int(bool(data.get("is_favorite", bool(row["is_favorite"])))), memory_id))
        conn.commit()
    return jsonify({"message": "Memory updated"})
