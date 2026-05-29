from datetime import datetime

from flask import Flask

from config import Config
from models.seed_model import seed_database
from routes.admin import admin_bp
from routes.auth import auth_bp
from routes.student import student_bp
from utils.database import close_db, init_db
from utils.helpers import rupee


def create_app():
    """Create and configure the HostelEase Flask application."""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Register blueprints so each feature area owns its own routes.
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(student_bp)

    # Close SQLite connections automatically after each request.
    app.teardown_appcontext(close_db)

    @app.context_processor
    def inject_template_helpers():
        return {"now": datetime.now(), "rupee": rupee}

    # Prepare database tables and demo data at startup.
    with app.app_context():
        init_db()
        seed_database()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
