# HostelEase

HostelEase is a modular Flask + SQLite hostel management system built for a realistic college hostel workflow. It includes student and warden logins, room allocation, complaints, fees, notices, analytics and weekly mess menu management.

## Features

- Student and Admin/Warden authentication with Flask sessions
- Student dashboard for room details, fee status, complaints, notices, profile and mess menu
- Admin dashboard with total students, rooms, occupied rooms, pending complaints and fee collection summary
- Room management with capacity, occupied seats, available seats and status
- Complaint tracking with category, priority and status updates
- Fee records with total fee, paid amount, pending amount, due date and payment status
- Notice board for hostel announcements
- Mess menu management for all seven days
- Responsive Bootstrap dark dashboard with sidebar navigation and dark mode toggle
- SQLite database with Indian college-style sample data

## Project Structure

```text
Hostel management system/
├── app.py
├── config.py
├── README.md
├── requirements.txt
├── database/
│   ├── schema.sql
│   └── hostelease.db
├── models/
│   ├── user_model.py
│   ├── student_model.py
│   ├── room_model.py
│   ├── complaint_model.py
│   ├── fee_model.py
│   ├── notice_model.py
│   └── mess_model.py
├── routes/
│   ├── auth.py
│   ├── admin.py
│   └── student.py
├── utils/
│   ├── database.py
│   ├── decorators.py
│   └── helpers.py
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── dashboard.css
│   │   └── dark-theme.css
│   └── js/
│       ├── dashboard.js
│       ├── charts.js
│       └── theme.js
└── templates/
    ├── layouts/
    ├── auth/
    ├── admin/
    └── student/
```

## Installation

1. Create and activate a virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Run the application.

```bash
python app.py
```

4. Open the local URL shown in the terminal, usually:

```text
http://127.0.0.1:5000
```

The database is created automatically at first run inside the `database` folder.

## Demo Accounts

| Role | Username | Password |
| --- | --- | --- |
| Admin/Warden | `warden` | `admin123` |
| Student | `rahul` | `student123` |
| Student | `ananya` | `student123` |

## Live Demo

🔗 https://hostelease-2-dr5k.onrender.com
