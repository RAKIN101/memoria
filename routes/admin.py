from flask import Blueprint, render_template, session, redirect, url_for
from database import db_connection

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin")
def admin():
    if not session.get("admin_authenticated"):
        return redirect(url_for("auth.login"))
    with db_connection() as conn:
        memories = conn.execute("SELECT * FROM memories ORDER BY id DESC").fetchall()
        tracks = conn.execute("SELECT id, title, artist, filename FROM tracks ORDER BY id DESC").fetchall()
    return render_template("admin.html", memories=[dict(row) for row in memories], tracks=[dict(row) for row in tracks])
