import os
import sqlite3

from flask import current_app, g


def get_db():
    """Open one SQLite connection per request and reuse it."""
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(error=None):
    """Close the request database connection."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def query_all(sql, args=()):
    return get_db().execute(sql, args).fetchall()


def query_one(sql, args=()):
    return get_db().execute(sql, args).fetchone()


def execute(sql, args=()):
    db = get_db()
    db.execute(sql, args)
    db.commit()


def execute_many(sql, rows):
    db = get_db()
    db.executemany(sql, rows)
    db.commit()


def init_db():
    """Create database tables from schema.sql if the database is new."""
    os.makedirs(os.path.dirname(current_app.config["DATABASE"]), exist_ok=True)
    schema_path = os.path.join(current_app.root_path, "database", "schema.sql")
    with open(schema_path, "r", encoding="utf-8") as schema_file:
        get_db().executescript(schema_file.read())
    get_db().commit()
