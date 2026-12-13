# Registro de Decisiones Técnicas — PropLedger

## ADR-001: Inicio con estructura convencional Flask (`app/`) y almacén en memoria
- **Fecha:** 2026-12-13
- **Estado:** Aceptada
- **Contexto:** La asignación de inicio del proyecto requiere definir alcance, historia pequeña (`HU-01`), criterios de aceptación, una capa vertical funcional y pruebas automatizadas antes de avanzar a capas más complejas.
- **Decisión:** Implementar la aplicación con el patrón Application Factory (`create_app()`), Blueprints bajo `app/routes/`, modelos de dominio en `app/models.py`, reglas de negocio en `app/services.py` y almacenamiento inicial en memoria (`app/store.py`) usando `Decimal` para montos monetarios.
- **Consecuencias:** Permite validar y probar de punta a punta el flujo de creación y listado de propiedades (`POST /properties` y `GET /properties`) con `pytest` desde el primer día. Cuando se incorpore PostgreSQL y SQLAlchemy, solo se sustituirá la capa de persistencia sin reescribir las reglas de negocio ni los contratos HTTP.