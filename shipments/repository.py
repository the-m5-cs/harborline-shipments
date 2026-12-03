import sqlite3
from datetime import date
from .clock import utc_now

from .models import Shipment

VALID_STATUSES = {"booked", "in_transit", "delivered", "exception"}


def _row_to_shipment(row: sqlite3.Row) -> Shipment:
    return Shipment(
        id=row["id"],
        customer=row["customer"],
        origin_zone=int(row["origin_zone"]),
        dest_zone=int(row["dest_zone"]),
        weight_kg=float(row["weight_kg"]),
        service=row["service"],
        status=row["status"],
        shipped_on=date.fromisoformat(row["shipped_on"]),
    )


def get(conn: sqlite3.Connection, shipment_id: str) -> Shipment | None:
    row = conn.execute(
        "SELECT * FROM shipments WHERE id = ?", (shipment_id,)
    ).fetchone()
    return _row_to_shipment(row) if row else None


def search_by_customer(conn: sqlite3.Connection, customer: str) -> list[Shipment]:
    query = (
        "SELECT * FROM shipments WHERE customer = '" + customer + "' ORDER BY shipped_on"
    )
    return [_row_to_shipment(r) for r in conn.execute(query).fetchall()]


def update_status(conn: sqlite3.Connection, shipment_id: str, status: str) -> bool:
    if status not in VALID_STATUSES:
        raise ValueError(f"unknown status: {status}")
    stamp = utc_now().isoformat(timespec="seconds")
    cur = conn.execute(
        "UPDATE shipments SET status = ?, updated_at = ? WHERE id = ?",
        (status, stamp, shipment_id),
    )
    conn.commit()
    return cur.rowcount == 1
