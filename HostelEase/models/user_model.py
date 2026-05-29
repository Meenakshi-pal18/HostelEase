from werkzeug.security import generate_password_hash

from utils.database import get_db, query_one


def get_user_by_username(username):
    return query_one("SELECT * FROM users WHERE username = ?", (username,))


def create_student_user(form, password):
    """Create a login record for a student and return the new user id."""
    cur = get_db().execute(
        """
        INSERT INTO users (username, password, role, name, email, phone)
        VALUES (?, ?, 'student', ?, ?, ?)
        """,
        (
            form["username"].strip(),
            generate_password_hash(password),
            form["name"].strip(),
            form["email"].strip(),
            form["phone"].strip(),
        ),
    )
    return cur.lastrowid


def create_user_for_admin(form):
    """Admin-created student accounts use a known default password."""
    cur = get_db().execute(
        "INSERT INTO users (username, password, role, name, email, phone) VALUES (?, ?, 'student', ?, ?, ?)",
        (
            form["username"].strip(),
            generate_password_hash("student123"),
            form["name"].strip(),
            form["email"].strip(),
            form["phone"].strip(),
        ),
    )
    return cur.lastrowid


def update_contact(user_id, email, phone):
    get_db().execute("UPDATE users SET email = ?, phone = ? WHERE id = ?", (email, phone, user_id))
