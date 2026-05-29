from utils.database import get_db, query_all, query_one


def create_default_fee(student_id, due_date):
    get_db().execute(
        """
        INSERT INTO fees (student_id, total_fee, paid_amount, due_date, payment_status)
        VALUES (?, 84000, 0, ?, 'Unpaid')
        """,
        (student_id, due_date),
    )


def create_fee_from_admin(student_id, form):
    get_db().execute(
        "INSERT INTO fees (student_id, total_fee, paid_amount, due_date, payment_status) VALUES (?, ?, ?, ?, ?)",
        (student_id, form["total_fee"], form["paid_amount"], form["due_date"], form["payment_status"]),
    )


def get_student_fee(student_id):
    return query_one("SELECT *, total_fee - paid_amount AS pending FROM fees WHERE student_id = ?", (student_id,))


def get_all_fees():
    return query_all(
        """
        SELECT f.*, (f.total_fee - f.paid_amount) AS pending, u.name, s.roll_no
        FROM fees f
        JOIN students s ON f.student_id = s.id
        JOIN users u ON s.user_id = u.id
        ORDER BY f.due_date
        """
    )


def get_fee_summary():
    return query_one("SELECT SUM(total_fee) AS total, SUM(paid_amount) AS paid FROM fees")


def update_fee(form):
    total = float(form["total_fee"])
    paid = float(form["paid_amount"])
    status = "Paid" if paid >= total else ("Partial" if paid > 0 else "Unpaid")
    get_db().execute(
        "UPDATE fees SET total_fee = ?, paid_amount = ?, due_date = ?, payment_status = ? WHERE id = ?",
        (total, paid, form["due_date"], status, form["fee_id"]),
    )
