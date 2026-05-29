from utils.database import get_db, query_all


def get_notices(limit=None):
    sql = "SELECT * FROM notices ORDER BY created_at DESC"
    if limit:
        sql += f" LIMIT {int(limit)}"
    return query_all(sql)


def create_notice(form):
    get_db().execute(
        "INSERT INTO notices (title, content, audience) VALUES (?, ?, ?)",
        (form["title"].strip(), form["content"].strip(), form["audience"].strip()),
    )
