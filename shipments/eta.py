from datetime import datetime, timedelta
from .clock import utc_now
from .pricing import zones_crossed

TRANSIT_DAYS = {"ground": 2, "express": 1, "overnight": 0}


def estimate_delivery(service: str, origin_zone: int, dest_zone: int,
                      now: datetime | None = None) -> datetime:
    """Return the estimated delivery time in UTC."""
    if service not in TRANSIT_DAYS:
        raise ValueError(f"unknown service: {service}")
    start = now or utc_now()
    days = TRANSIT_DAYS[service]
    if service == "ground":
        days += zones_crossed(origin_zone, dest_zone) // 2
    eta = start + timedelta(days=max(days, 0), hours=18 if service == "overnight" else 0)
    # skip weekends
    while eta.weekday() >= 5:
        eta += timedelta(days=1)
    return eta

# We made this file to use the shared clock. 
