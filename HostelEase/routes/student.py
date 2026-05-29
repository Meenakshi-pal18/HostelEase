from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from models.complaint_model import create_complaint, get_student_complaints
from models.fee_model import get_student_fee
from models.mess_model import get_weekly_menu
from models.notice_model import get_notices
from models.student_model import get_current_student, update_profile
from models.user_model import update_contact
from utils.database import get_db
from utils.decorators import login_required


student_bp = Blueprint("student", __name__, url_prefix="/student")


@student_bp.route("/")
@login_required("student")
def dashboard():
    student = get_current_student(session["user_id"])
    return render_template(
        "student/dashboard.html",
        student=student,
        fee=get_student_fee(student["id"]),
        complaints=get_student_complaints(student["id"], limit=4),
        notices=get_notices(limit=5),
        menu=get_weekly_menu(),
    )


@student_bp.route("/complaints", methods=["GET", "POST"])
@login_required("student")
def complaints():
    student = get_current_student(session["user_id"])
    if request.method == "POST":
        create_complaint(student["id"], request.form)
        get_db().commit()
        flash("Complaint submitted. The hostel office can now track it.", "success")
        return redirect(url_for("student.complaints"))
    return render_template("student/complaints.html", complaints=get_student_complaints(student["id"]))


@student_bp.route("/profile", methods=["GET", "POST"])
@login_required("student")
def profile():
    student = get_current_student(session["user_id"])
    if request.method == "POST":
        update_contact(session["user_id"], request.form["email"].strip(), request.form["phone"].strip())
        update_profile(student["id"], request.form)
        get_db().commit()
        flash("Profile updated.", "success")
        return redirect(url_for("student.profile"))
    return render_template("student/profile.html", student=student)


@student_bp.route("/notices")
@login_required("student")
def notices():
    return render_template("student/notices.html", notices=get_notices())


@student_bp.route("/mess")
@login_required("student")
def mess():
    return render_template("student/mess.html", menu=get_weekly_menu())
