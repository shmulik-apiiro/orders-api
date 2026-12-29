import sqlite3

import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    path = str(tmp_path / "t.db")
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE orders (id INTEGER, customer TEXT, region TEXT, status TEXT, total REAL)")
    con.execute("INSERT INTO orders VALUES (1, 'acme', 'eu', 'open', 10), (2, 'globex', 'us', 'paid', 20)")
    con.commit()
    con.close()
    return create_app(path).test_client()


def test_orders_by_status(client):
    assert [o["id"] for o in client.get("/reports/orders?status=paid").json] == [2]
