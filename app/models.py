from dataclasses import dataclass
from decimal import Decimal

VALID_PROPERTY_TYPES = {"apartamento", "local", "oficina"}
VALID_PROPERTY_STATUSES = {"disponible", "alquilado", "mantenimiento"}

@dataclass
class Property:
    id: int
    code: str
    name: str
    property_type: str
    address: str
    monthly_rent_ref: Decimal
    status: str = "disponible"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "code": self.code,
            "name": self.name,
            "property_type": self.property_type,
            "address": self.address,
            "monthly_rent_ref": self.monthly_rent_ref,
            "status": self.status,
        }