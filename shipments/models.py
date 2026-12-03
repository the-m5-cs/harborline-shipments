from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Shipment:
    id: str
    customer: str
    origin_zone: int
    dest_zone: int
    weight_kg: float
    service: str
    status: str
    shipped_on: date

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "customer": self.customer,
            "origin_zone": self.origin_zone,
            "dest_zone": self.dest_zone,
            "weight_kg": self.weight_kg,
            "service": self.service,
            "status": self.status,
            "shipped_on": self.shipped_on.isoformat(),
        }
