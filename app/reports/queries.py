from app.db import get_db


def orders_by_status(status):
    rows = get_db().execute(
        "SELECT id, customer, total FROM orders WHERE status = ?", (status,)
    )
    return [dict(r) for r in rows]
