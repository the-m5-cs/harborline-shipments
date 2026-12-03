# harborline-shipments

Shipment lookup and rate-quote API for **Harborline Freight**, a fictional regional carrier.
All customers, shipments and rates in this repository are made up.

## Layout

| Module | Purpose |
| --- | --- |
| `shipments/api.py` | Flask routes: `/health`, `/shipments`, `/shipments/<id>`, `/quote` |
| `shipments/repository.py` | SQLite queries for shipments |
| `shipments/pricing.py` | Rate card and zone surcharges |
| `shipments/eta.py` | Delivery estimates |
| `shipments/db.py` | Schema and CSV loader |
| `data/shipments.csv` | 240 sample shipments |

## Run locally

```bash
pip install -r requirements-dev.txt
pytest
python -m shipments.api
```
