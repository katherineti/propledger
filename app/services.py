from decimal import Decimal, InvalidOperation 
from app.models import VALID_PROPERTY_TYPES, VALID_PROPERTY_STATUSES, Property
from app.store import PropertyStore

class ValidationError(Exception):
    pass

class DuplicatePropertyError(Exception):
    pass

class PropertyService:
    def __init__(self, store:PropertyStore):
        self.store = store

    def create_property(self, payload: dict | None) -> Property:
        if not isinstance(payload, dict):
            raise ValidationError("El cuerpo de la solicitud debe ser un objeto JSON válido.")

        required_fields = ["code", "name", "property_type", "address", "monthly_rent_ref"]
        missing = [
            field for field in required_fields
            if payload.get(field) is None or str(payload.get(field)).strip() == ""
        ]
        if missing:
            raise ValidationError(f"Campos obligatorios faltantes: {', '.join(missing)}.")

        code = str(payload["code"]).strip().upper()
        name = str(payload["name"]).strip()
        property_type = str(payload["property_type"]).strip().lower()
        address = str(payload["address"]).strip()

        if property_type not in VALID_PROPERTY_TYPES:
            allowed = ", ".join(sorted(VALID_PROPERTY_TYPES))
            raise ValidationError(f"Tipo de propiedad inválido. Valores permitidos: {allowed}.")

        status = str(payload.get("status", "disponible")).strip().lower()
        if status not in VALID_PROPERTY_STATUSES:
            allowed_status = ", ".join(sorted(VALID_PROPERTY_STATUSES))
            raise ValidationError(f"Estado inválido. Valores permitidos: {allowed_status}.")

        try:
            rent = Decimal(str(payload["monthly_rent_ref"]).strip())
        except (InvalidOperation, ValueError):
            raise ValidationError("El canon mensual referencial debe ser un número válido.")

        if rent.is_nan() or rent.is_infinite() or rent <= Decimal("0"):
            raise ValidationError("El canon mensual referencial debe ser mayor que 0.")

        if self.store.get_by_code(code) is not None:
            raise DuplicatePropertyError(f"Ya existe una propiedad con el código '{code}'.")

        return self.store.add(
            code=code,
            name=name,
            property_type=property_type,
            address=address,
            monthly_rent_ref=rent,
            status=status,
        )

    def list_properties(self) -> list[dict]:
        return [item.to_dict() for item in self.store.list_all()]