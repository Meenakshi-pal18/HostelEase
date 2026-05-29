from utils.database import get_db, query_all, query_one


def get_all_rooms():
    return query_all("SELECT *, capacity - occupied AS available FROM rooms ORDER BY room_number")


def count_rooms():
    return query_one("SELECT COUNT(*) AS count FROM rooms")["count"]


def count_occupied_rooms():
    return query_one("SELECT COUNT(*) AS count FROM rooms WHERE occupied > 0")["count"]


def get_available_rooms():
    return query_all(
        """
        SELECT *, capacity - occupied AS available FROM rooms
        WHERE status != 'Maintenance' AND occupied < capacity
        ORDER BY room_number
        """
    )


def create_room(form):
    get_db().execute(
        "INSERT INTO rooms (room_number, floor, capacity, occupied, status) VALUES (?, ?, ?, 0, ?)",
        (form["room_number"].strip(), form["floor"].strip(), form["capacity"], form["status"]),
    )


def increase_occupancy(room_id):
    get_db().execute("UPDATE rooms SET occupied = occupied + 1 WHERE id = ? AND occupied < capacity", (room_id,))


def decrease_occupancy(room_id):
    get_db().execute("UPDATE rooms SET occupied = MAX(occupied - 1, 0) WHERE id = ?", (room_id,))


def refresh_room_status(room_id):
    room = query_one("SELECT capacity, occupied FROM rooms WHERE id = ?", (room_id,))
    if not room:
        return
    status = "Full" if room["occupied"] >= room["capacity"] else "Available"
    get_db().execute("UPDATE rooms SET status = ? WHERE id = ? AND status != 'Maintenance'", (status, room_id))
