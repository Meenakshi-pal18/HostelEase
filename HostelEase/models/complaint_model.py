from utils.database import get_db, query_all


def get_recent_complaints(limit=5):
    return query_all(
        """
        SELECT c.*, u.name, s.roll_no FROM complaints c
        JOIN students s ON c.student_id = s.id
        JOIN users u ON s.user_id = u.id
        ORDER BY c.created_at DESC LIMIT ?
        """,
        (limit,),
    )


def get_all_complaints():
    return query_all(
        """
        SELECT c.*, u.name, s.roll_no, r.room_number FROM complaints c
        JOIN students s ON c.student_id = s.id
        JOIN users u ON s.user_id = u.id
        LEFT JOIN rooms r ON s.room_id = r.id
        ORDER BY c.created_at DESC
        """
    )


def get_student_complaints(student_id, limit=None):
    sql = "SELECT * FROM complaints WHERE student_id = ? ORDER BY created_at DESC"
    if limit:
        sql += f" LIMIT {int(limit)}"
    return query_all(sql, (student_id,))


def get_status_counts():
    return {row["status"]: row["count"] for row in query_all("SELECT status, COUNT(*) AS count FROM complaints GROUP BY status")}


def count_pending():
    return query_all("SELECT COUNT(*) AS count FROM complaints WHERE status != 'Resolved'")[0]["count"]


def create_complaint(student_id, form):
    get_db().execute(
        """
        INSERT INTO complaints (student_id, category, priority, subject, description)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            student_id,
            form["category"],
            form["priority"],
            form["subject"].strip(),
            form["description"].strip(),
        ),
    )


def update_status(complaint_id, status):
    get_db().execute(
        "UPDATE complaints SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
        (status, complaint_id),
    )
