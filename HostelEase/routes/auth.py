import sqlite3

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from models.fee_model import create_default_fee
from models.student_model import create_student_profile
from models.user_model import create_student_user, get_user_by_username
from utils.database import get_db
from utils.decorators import login_required
from utils.helpers import default_due_date


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("auth.dashboard"))
    return render_template("auth/login.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Handle both student and warden login."""
    selected_role = request.form.get("role", "admin")
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if selected_role not in {"admin", "student"}:
            flash("Choose Admin/Warden or Student before logging in.", "danger")
            return redirect(url_for("auth.login"))

        user = get_user_by_username(username)
        if user and check_password_hash(user["password"], password):
            if user["role"] != selected_role:
                flash(f"{user['name']} is not registered as {selected_role}. Choose the correct login type.", "danger")
                return render_template("auth/login.html", selected_role=selected_role)

            session.clear()
            session.update(user_id=user["id"], role=user["role"], name=user["name"])
            flash(f"Welcome back, {user['name'].split()[0]}!", "success")
            return redirect(url_for("auth.dashboard"))
        flash("Invalid username or password.", "danger")
    return render_template("auth/login.html", selected_role=selected_role)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Allow students to create their own account before room allocation."""
    if request.method == "POST":
        password = request.form.get("password", "")
        if password != request.form.get("confirm_password", ""):
            flash("Passwords do not match.", "danger")
            return redirect(url_for("auth.register"))

        try:
            db = get_db()
            user_id = create_student_user(request.form, password)
            student_id = create_student_profile(user_id, request.form, room_id=None)
            create_default_fee(student_id, default_due_date())
            db.commit()
            session.clear()
            session.update(user_id=user_id, role="student", name=request.form["name"].strip())
            flash("Account created. Room allocation will be done by the warden.", "success")
            return redirect(url_for("student.dashboard"))
        except sqlite3.IntegrityError:
            get_db().rollback()
            flash("Username or roll number already exists. Try a different one.", "danger")

    return render_template("auth/register.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "info")
    return redirect(url_for("auth.login"))


@auth_bp.route("/dashboard")
@login_required()
def dashboard():
    """Send logged-in users to the dashboard for their role."""
    if session["role"] == "admin":
        return redirect(url_for("admin.dashboard"))
    return redirect(url_for("student.dashboard"))
