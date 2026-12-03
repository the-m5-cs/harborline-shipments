import pytest

from shipments import db
from shipments.api import create_app


@pytest.fixture
def conn():
    c = db.connect()
    db.load_csv(c)
    yield c
    c.close()


@pytest.fixture
def client(conn):
    return create_app(conn).test_client()
