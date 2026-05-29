from utils.database import get_db, query_all, query_one


def create_student_profile(user_id, form, room_id=None):
    cur = get_db().execute(
        """
        INSERT INTO students (user_id, roll_no, course, year, guardian_name, guardian_phone, address, room_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            form["roll_no"].strip(),
            form["course"].strip(),
            form["year"].strip(),
            form["guardian_name"].strip(),
            form["guardian_phone"].strip(),
            form["address"].strip(),
            room_id,
        ),
    )
    return cur.lastrowid


def get_all_students():
    return query_all(
        """
        SELECT s.*, u.name, u.username, u.email, u.phone, r.room_number, f.total_fee, f.paid_amount, f.payment_status
        FROM students s
        JOIN users u ON s.user_id = u.id
        LEFT JOIN rooms r ON s.room_id = r.id
        LEFT JOIN fees f ON f.student_id = s.id
        ORDER BY u.name
        """
    )


def count_students():
    return query_one("SELECT COUNT(*) AS count FROM students")["count"]


def get_current_student(user_id):
    return query_one(
        """
        SELECT s.*, u.name, u.username, u.email, u.phone, r.room_number, r.floor, r.capacity, r.occupied, r.status AS room_status
        FROM students s
        JOIN users u ON s.user_id = u.id
        LEFT JOIN rooms r ON s.room_id = r.id
        WHERE u.id = ?
        """,
        (user_id,),
    )


def get_student_room(student_id):
    return query_one("SELECT room_id FROM students WHERE id = ?", (student_id,))


def allocate_room(student_id, room_id):
    get_db().execute("UPDATE students SET room_id = ? WHERE id = ?", (room_id, student_id))


def update_profile(student_id, form):
    get_db().execute(
        "UPDATE students SET guardian_name = ?, guardian_phone = ?, address = ? WHERE id = ?",
        (
            form["guardian_name"].strip(),
            form["guardian_phone"].strip(),
            form["address"].strip(),
            student_id,
        ),
    )
