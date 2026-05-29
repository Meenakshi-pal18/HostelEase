from datetime import date, timedelta

from werkzeug.security import generate_password_hash

from utils.database import execute_many, query_all, query_one


def seed_database():
    """Insert practical demo data only when the database is empty."""
    if query_one("SELECT id FROM users LIMIT 1"):
        return

    users = [
        ("warden", generate_password_hash("admin123"), "admin", "Dr. Meera Iyer", "warden@hostelease.edu", "9876500001"),
        ("rahul", generate_password_hash("student123"), "student", "Rahul Sharma", "rahul.sharma@college.edu", "9876543210"),
        ("ananya", generate_password_hash("student123"), "student", "Ananya Reddy", "ananya.reddy@college.edu", "9876512345"),
        ("imran", generate_password_hash("student123"), "student", "Imran Khan", "imran.khan@college.edu", "9876598765"),
        ("neha", generate_password_hash("student123"), "student", "Neha Patil", "neha.patil@college.edu", "9876567890"),
    ]
    execute_many("INSERT INTO users (username, password, role, name, email, phone) VALUES (?, ?, ?, ?, ?, ?)", users)

    rooms = [
        ("A-101", "Ground Floor", 3, 2, "Available"),
        ("A-102", "Ground Floor", 3, 3, "Full"),
        ("B-201", "First Floor", 2, 1, "Available"),
        ("B-202", "First Floor", 4, 3, "Available"),
        ("C-301", "Second Floor", 2, 0, "Maintenance"),
        ("C-302", "Second Floor", 4, 2, "Available"),
    ]
    execute_many("INSERT INTO rooms (room_number, floor, capacity, occupied, status) VALUES (?, ?, ?, ?, ?)", rooms)

    user_rows = {row["username"]: row["id"] for row in query_all("SELECT id, username FROM users")}
    room_rows = {row["room_number"]: row["id"] for row in query_all("SELECT id, room_number FROM rooms")}
    students = [
        (user_rows["rahul"], "CSE22H041", "B.Tech CSE", "3rd Year", "Mahesh Sharma", "9822011111", "Nagpur, Maharashtra", room_rows["A-101"]),
        (user_rows["ananya"], "ECE23H018", "B.Tech ECE", "2nd Year", "Ravi Reddy", "9848022222", "Vijayawada, Andhra Pradesh", room_rows["A-102"]),
        (user_rows["imran"], "ME22H027", "B.Tech Mechanical", "3rd Year", "Salim Khan", "9819033333", "Bhopal, Madhya Pradesh", room_rows["B-201"]),
        (user_rows["neha"], "CIV24H009", "B.Tech Civil", "1st Year", "Suresh Patil", "9765044444", "Pune, Maharashtra", room_rows["B-202"]),
    ]
    execute_many(
        """
        INSERT INTO students (user_id, roll_no, course, year, guardian_name, guardian_phone, address, room_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        students,
    )

    student_rows = {row["roll_no"]: row["id"] for row in query_all("SELECT id, roll_no FROM students")}
    complaints = [
        (student_rows["CSE22H041"], "Internet", "High", "Wi-Fi not working in A Block", "Speed drops every evening after 8 PM.", "In Progress"),
        (student_rows["ECE23H018"], "Water", "Medium", "Water cooler filter change", "Cooler near A-102 needs cleaning.", "Pending"),
        (student_rows["ME22H027"], "Mess", "Low", "Chapati quality issue", "Chapatis were hard during dinner twice this week.", "Resolved"),
    ]
    execute_many(
        "INSERT INTO complaints (student_id, category, priority, subject, description, status) VALUES (?, ?, ?, ?, ?, ?)",
        complaints,
    )

    fees = [
        (student_rows["CSE22H041"], 84000, 60000, str(date.today() + timedelta(days=22)), "Partial"),
        (student_rows["ECE23H018"], 84000, 84000, str(date.today() + timedelta(days=45)), "Paid"),
        (student_rows["ME22H027"], 78000, 40000, str(date.today() + timedelta(days=12)), "Partial"),
        (student_rows["CIV24H009"], 76000, 0, str(date.today() + timedelta(days=8)), "Unpaid"),
    ]
    execute_many("INSERT INTO fees (student_id, total_fee, paid_amount, due_date, payment_status) VALUES (?, ?, ?, ?, ?)", fees)

    notices = [
        ("Water Tank Cleaning", "A Block water supply will pause from 10 AM to 12 PM on Sunday.", "All Students"),
        ("Hostel Night Attendance", "Students must mark biometric attendance before 10:00 PM.", "All Students"),
        ("Mess Feedback Meeting", "Mess committee meeting is scheduled in the dining hall at 5 PM Friday.", "Mess Committee"),
    ]
    execute_many("INSERT INTO notices (title, content, audience) VALUES (?, ?, ?)", notices)

    menu = [
        ("Monday", "Poha, banana, tea", "Rajma rice, salad, curd", "Samosa, tea", "Roti, paneer masala, dal"),
        ("Tuesday", "Idli sambhar, chutney", "Veg pulao, raita", "Bread pakora, coffee", "Roti, aloo gobi, dal fry"),
        ("Wednesday", "Aloo paratha, curd", "Chole rice, salad", "Bhel, tea", "Roti, egg curry / soya curry"),
        ("Thursday", "Upma, sprouts, tea", "Dal tadka, rice, bhindi", "Pav bhaji", "Roti, mix veg, kheer"),
        ("Friday", "Dosa, chutney", "Kadhi rice, papad", "Noodles", "Veg biryani, raita"),
        ("Saturday", "Bread omelette / veg sandwich", "Aloo matar, roti, rice", "Cutlet, tea", "Dal makhani, jeera rice"),
        ("Sunday", "Chole bhature", "Special thali, sweet", "Fruit chaat", "Roti, chicken curry / paneer curry"),
    ]
    execute_many("INSERT INTO mess_menu (day, breakfast, lunch, snacks, dinner) VALUES (?, ?, ?, ?, ?)", menu)
