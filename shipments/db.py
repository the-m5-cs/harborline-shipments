import csv
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS shipments (
    id TEXT PRIMARY KEY,
    customer TEXT NOT NULL,
    origin_zone INTEGER NOT NULL,
    dest_zone INTEGER NOT NULL,
    weight_kg REAL NOT NULL,
    service TEXT NOT NULL,
    status TEXT NOT NULL,
    shipped_on TEXT NOT NULL,
    updated_at TEXT
);
"""

DEFAULT_CSV = Path(__file__).resolve().parent.parent / "data" / "shipments.csv"


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def load_csv(conn: sqlite3.Connection, csv_path: Path = DEFAULT_CSV) -> int:
    with open(csv_path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    conn.executemany(
        "INSERT INTO shipments (id, customer, origin_zone, dest_zone, weight_kg,"
        " service, status, shipped_on) VALUES (:id, :customer, :origin_zone,"
        " :dest_zone, :weight_kg, :service, :status, :shipped_on)",
        rows,
    )
    conn.commit()
    return len(rows)
