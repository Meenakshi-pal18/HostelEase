from datetime import date, datetime, timedelta


def default_due_date(days=30):
    """Return a simple hostel fee due date for new accounts."""
    return str(date.today() + timedelta(days=days))


def current_year():
    return datetime.now().year


def rupee(value):
    """Format numbers in a simple rupee style used across dashboards."""
    return "Rs. {:,.0f}".format(value or 0)
