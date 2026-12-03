"""Rate card for Harborline Freight (fictional)."""

BASE_RATE = {"ground": 6.50, "express": 14.00, "overnight": 29.00}
PER_KG = {"ground": 0.85, "express": 1.60, "overnight": 2.75}
FUEL_SURCHARGE = 0.12
ZONE_STEP = 0.08  # +8% per zone crossed


def zones_crossed(origin_zone: int, dest_zone: int) -> int:
    for z in (origin_zone, dest_zone):
        if not 1 <= z <= 8:
            raise ValueError(f"zone out of range: {z}")
    return abs(dest_zone - origin_zone)


def quote(service: str, weight_kg: float, origin_zone: int, dest_zone: int) -> float:
    if service not in BASE_RATE:
        raise ValueError(f"unknown service: {service}")
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    billable = max(weight_kg, 0.5)
    subtotal = BASE_RATE[service] + PER_KG[service] * billable
    subtotal *= 1 + ZONE_STEP * zones_crossed(origin_zone, dest_zone)
    return round(subtotal * (1 + FUEL_SURCHARGE), 2)
