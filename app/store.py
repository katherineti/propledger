from app.models import Property

class PropertyStore:
    def __init__(self)->None:
        self._items: list[Property] = [] #Error1 en el testeo: "AttributeError: el objeto 'PropertyStore' no tiene el atributo '_items'" -> Solucion: inicializar _items con []
        self._next_id: int = 1

    def add(
        self,
        *,
        code: str,
        name: str,
        property_type: str,
        address: str,
        monthly_rent_ref: Decimal,
        status: str = "disponible"
    ) -> Property:
        prop = Property(
            id= self._next_id,
            code = code,
            name= name,
            property_type= property_type,
            address = address,
            monthly_rent_ref = monthly_rent_ref,
            status = status,
        )
        self._next_id += 1
        self._items.append(prop)
        return prop

    def get_by_code(self, code: str) -> Property | None:
        normalized = code.strip().lower()

        for item in self._items:
            if item.code.strip().lower() == normalized:
                return item
            return None

    def list_all(self) -> list[Property]:
        return list(self._items)