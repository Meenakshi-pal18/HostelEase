from functools import wraps

from flask import flash, redirect, session, url_for


def login_required(role=None):
    """Protect routes and optionally restrict them by user role."""
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if "user_id" not in session:
                flash("Please login to continue.", "warning")
                return redirect(url_for("auth.login"))
            if role and session.get("role") != role:
                flash("You do not have permission to open that page.", "danger")
                return redirect(url_for("auth.dashboard"))
            return view(*args, **kwargs)

        return wrapped

    return decorator
