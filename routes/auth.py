from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from database import db_connection
from secrets import compare_digest

auth_bp = Blueprint("auth", __name__)

def valid_csrf():
    token = request.form.get("csrf_token")
    return token and compare_digest(token, session.get("csrf_token", ""))

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if not valid_csrf():
            return render_template("login.html", error="Invalid security token."), 403
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        with db_connection() as conn:
            user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["admin_authenticated"] = True
            session["user_id"] = user["id"]
            session["csrf_token"] = __import__("secrets").token_hex(32)
            return redirect(url_for("admin.admin"))
        return render_template("login.html", error="Invalid username or password."), 401
    return render_template("login.html")

@auth_bp.route("/logout", methods=["POST"])
def logout():
    if not valid_csrf():
        return {"error": "Invalid security token"}, 403
    session.clear()
    return redirect(url_for("gallery.index"))
