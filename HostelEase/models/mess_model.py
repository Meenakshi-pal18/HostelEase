from utils.database import get_db, query_all


def get_weekly_menu():
    return query_all("SELECT * FROM mess_menu ORDER BY id")


def update_day_menu(form):
    get_db().execute(
        """
        UPDATE mess_menu
        SET breakfast = ?, lunch = ?, snacks = ?, dinner = ?, updated_at = CURRENT_TIMESTAMP
        WHERE day = ?
        """,
        (form["breakfast"], form["lunch"], form["snacks"], form["dinner"], form["day"]),
    )
