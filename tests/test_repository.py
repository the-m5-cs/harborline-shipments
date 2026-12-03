import pytest

from shipments import repository


def test_get_known_shipment(conn):
    s = repository.get(conn, "HLF-100001")
    assert s is not None and s.customer


def test_search_by_customer_returns_only_that_customer(conn):
    rows = repository.search_by_customer(conn, "Bluefin Outfitters")
    assert rows and all(r.customer == "Bluefin Outfitters" for r in rows)


def test_update_status(conn):
    assert repository.update_status(conn, "HLF-100002", "delivered")
    assert repository.get(conn, "HLF-100002").status == "delivered"


def test_update_status_rejects_unknown(conn):
    with pytest.raises(ValueError):
        repository.update_status(conn, "HLF-100002", "lost-in-space")
