from flask import Blueprint, jsonify, request

from app.services import DuplicatePropertyError, ValidationError, PropertyService
from app.store import PropertyStore

properties_bp = Blueprint("properties", __name__, url_prefix="/properties")

_store = PropertyStore()
_service = PropertyService(_store)


@properties_bp.get("")
def get_properties():
    items = _service.list_properties()
    return jsonify({"data": items, "count": len(items)}), 200


@properties_bp.post("")
def create_property():
    payload = request.get_json(silent=True)
    try:
        created = _service.create_property(payload)
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400
    except DuplicatePropertyError as exc:
        return jsonify({"error": str(exc)}), 409

    return jsonify({"data": created.to_dict()}), 201