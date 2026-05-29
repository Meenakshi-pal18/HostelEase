import sqlite3

from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.complaint_model import count_pending, get_all_complaints, get_recent_complaints, get_status_counts, update_status
from models.fee_model import create_fee_from_admin, get_all_fees, get_fee_summary, update_fee
from models.mess_model import get_weekly_menu, update_day_menu
from models.notice_model import create_notice, get_notices
from models.room_model import count_occupied_rooms, count_rooms, create_room, decrease_occupancy, get_all_rooms, get_available_rooms, increase_occupancy, refresh_room_status
from models.student_model import allocate_room as save_room_allocation
from models.student_model import count_students, create_student_profile, get_all_students, get_student_room
from models.user_model import create_user_for_admin
from utils.database import get_db
from utils.decorators import login_required


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def dashboard_stats():
    """Small analytics summary used on the warden dashboard."""
    fee_summary = get_fee_summary()
    return {
        "total_students": count_students(),
        "total_rooms": count_rooms(),
        "occupied_rooms": count_occupied_rooms(),
        "pending_complaints": count_pending(),
        "fee_total": fee_summary["total"] or 0,
        "fee_paid": fee_summary["paid"] or 0,
    }


@admin_bp.route("/")
@login_required("admin")
def dashboard():
    return render_template(
        "admin/dashboard.html",
        stats=dashboard_stats(),
        rooms=get_all_rooms(),
        complaints=get_recent_complaints(),
        notices=get_notices(limit=4),
        status_counts=get_status_counts(),
    )


@admin_bp.route("/students", methods=["GET", "POST"])
@login_required("admin")
def students():
    if request.method == "POST":
        room_id = request.form.get("room_id") or None
        try:
            db = get_db()
            user_id = create_user_for_admin(request.form)
            student_id = create_student_profile(user_id, request.form, room_id=room_id)
            create_fee_from_admin(student_id, request.form)
            if room_id:
                increase_occupancy(room_id)
                refresh_room_status(room_id)
            db.commit()
            flash("Student added. Default password is student123.", "success")
        except sqlite3.IntegrityError:
            get_db().rollback()
            flash("Username or roll number already exists.", "danger")
        return redirect(url_for("admin.students"))

    return render_template("admin/students.html", students=get_all_students(), rooms=get_available_rooms())


@admin_bp.route("/rooms", methods=["GET", "POST"])
@login_required("admin")
def rooms():
    if request.method == "POST":
        create_room(request.form)
        get_db().commit()
        flash("Room added successfully.", "success")
        return redirect(url_for("admin.rooms"))
    return render_template("admin/rooms.html", rooms=get_all_rooms())


@admin_bp.route("/allocate", methods=["POST"])
@login_required("admin")
def allocate_room():
    student_id = request.form["student_id"]
    new_room_id = request.form["room_id"]
    current = get_student_room(student_id)
    if current and current["room_id"]:
        decrease_occupancy(current["room_id"])
        refresh_room_status(current["room_id"])
    save_room_allocation(student_id, new_room_id)
    increase_occupancy(new_room_id)
    refresh_room_status(new_room_id)
    get_db().commit()
    flash("Room allocation updated.", "success")
    return redirect(url_for("admin.students"))


@admin_bp.route("/complaints", methods=["GET", "POST"])
@login_required("admin")
def complaints():
    if request.method == "POST":
        update_status(request.form["complaint_id"], request.form["status"])
        get_db().commit()
        flash("Complaint status updated.", "success")
        return redirect(url_for("admin.complaints"))
    return render_template("admin/complaints.html", complaints=get_all_complaints())


@admin_bp.route("/fees", methods=["GET", "POST"])
@login_required("admin")
def fees():
    if request.method == "POST":
        update_fee(request.form)
        get_db().commit()
        flash("Fee record updated.", "success")
        return redirect(url_for("admin.fees"))
    return render_template("admin/fees.html", fees=get_all_fees())


@admin_bp.route("/notices", methods=["GET", "POST"])
@login_required("admin")
def notices():
    if request.method == "POST":
        create_notice(request.form)
        get_db().commit()
        flash("Notice posted.", "success")
        return redirect(url_for("admin.notices"))
    return render_template("admin/notices.html", notices=get_notices())


@admin_bp.route("/mess", methods=["GET", "POST"])
@login_required("admin")
def mess():
    if request.method == "POST":
        update_day_menu(request.form)
        get_db().commit()
        flash(f"{request.form['day']} menu updated.", "success")
        return redirect(url_for("admin.mess"))
    return render_template("admin/mess.html", menu=get_weekly_menu())
