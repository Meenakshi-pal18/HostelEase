import os


class Config:
    """Basic app settings kept in one place for easier maintenance."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "hostelease-dev-secret-change-before-deploy")
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DATABASE = os.path.join(BASE_DIR, "database", "hostelease.db")
