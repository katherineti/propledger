# PropLedger — Sistema de Administración de Alquileres e Inmuebles

## 1. Problema y Propuesta de Valor
Los propietarios de múltiples inmuebles, corredores inmobiliarios y pequeñas administradoras de condominios o locales comerciales suelen gestionar contratos, vencimientos, abonos parciales y morosidad mediante hojas de cálculo manuales. Esto provoca errores en el cálculo de saldos pendientes, falta de visibilidad sobre la tasa de ocupación real y pérdida de tiempo al emitir estados de cuenta mensuales.

**PropLedger** centraliza la gestión operativa y financiera de carteras inmobiliarias, automatizando el control de contratos vigentes, el registro de pagos por inmueble/inquilino, la detección de morosidad y la generación de reportes ejecutivos listos para auditoría.

---

## 2. Usuarios y Roles
- **Administrador (`admin`):** Control total del sistema. Gestiona usuarios, propiedades, inquilinos, contratos, pagos, tablero de indicadores y exportación de reportes financieros.
- **Gestor / Operador (`manager`):** Registra inquilinos, crea contratos y carga pagos/abonos, pero no puede eliminar propiedades ni modificar configuraciones críticas o usuarios.

---

## 3. Alcance del MVP (Versión 1.0)
### Incluido en el MVP (Producto Mínimo Viable):
- Autenticación segura y control de acceso por roles (`admin`, `manager`).
- CRUD completo de **Propiedades** (apartamentos, locales, oficinas) con estado (`disponible`, `alquilado`, `mantenimiento`).
- CRUD completo de **Inquilinos** con datos de contacto e identificación única.
- Gestión de **Contratos de Arrendamiento** (validando que una propiedad no tenga dos contratos activos simultáneos).
- Registro de **Pagos y Abonos** vinculados a un contrato, con cálculo automático de saldo pendiente y estado (`pagado`, `parcial`, `vencido`).
- **Dashboard interactivo** con KPIs clave (Tasa de Ocupación %, Recaudación del Mes, Cartera Vencida), gráficos dinámicos (Chart.js) y tabla paginada con filtros.
- **Exportación de reportes** filtrados en formatos **CSV** y **Excel (`.xlsx`)**.

### Fuera del alcance del MVP (Futuras versiones):
- Pasarela de pagos en línea integrada (Stripe/PayPal).
- Portal de autogestión para que el inquilino inicie sesión.
- Envío automático de recordatorios por WhatsApp o correo electrónico.

---

## 4. Entidades del Modelo de Datos

1. **`users`**
   - `id`, `full_name`, `email` (único), `password_hash`, `role` (`admin` | `manager`), `created_at`
2. **`properties`**
   - `id`, `code` (único, ej. `TORRE-A-101`), `name`, `property_type` (`apartamento` | `local` | `oficina`), `address`, `monthly_rent_ref`, `status` (`disponible` | `alquilado` | `mantenimiento`), `owner_id` (FK -> `users.id`)
3. **`tenants`**
   - `id`, `document_id` (único — Cédula/RIF/DNI), `full_name`, `email`, `phone`, `created_at`
4. **`lease_contracts`** (`1:N` con `properties` y `tenants`)
   - `id`, `property_id` (FK), `tenant_id` (FK), `start_date`, `end_date`, `monthly_amount`, `payment_day` (1..28), `status` (`activo` | `finalizado` | `cancelado`)
5. **`payments`** (`1:N` con `lease_contracts`)
   - `id`, `contract_id` (FK), `period_month` (`YYYY-MM`), `amount_paid`, `payment_date`, `payment_method` (`transferencia` | `efectivo` | `zelle` | `pago_movil`), `reference_code`, `notes`

---

## 5. Historia de Usuario y Criterios de Aceptación (Iteración 1)

### HU-01: Registro y Listado de Propiedades
> **Como** administrador o gestor, **quiero** registrar una propiedad con su código único, nombre, tipo, dirección y canon mensual referencial, y verla listada **para** iniciar el control de mi cartera de inmuebles.

**Criterios de Aceptación:**
- **Dado** datos válidos enviados a `POST /properties`, **cuando** se procesa la solicitud, **entonces** se crea la propiedad con estado `disponible` por defecto (`201 Created`) y aparece al consultar `GET /properties` (`200 OK`).
- **Dado** un campo obligatorio faltante, un tipo de propiedad inválido o un canon mensual menor o igual a `0` (o no numérico), **cuando** se intenta crear la propiedad, **entonces** el sistema rechaza la operación con `400 Bad Request` y un mensaje descriptivo sin guardar el registro.
- **Dado** un `code` ya registrado previamente (sin importar mayúsculas/minúsculas), **cuando** se intenta crear otra propiedad con ese código, **entonces** el sistema bloquea el duplicado con `409 Conflict`.

---

## 6. Ejecución Local y Pruebas (Iteración 1)

```bash
# 1. Activar entorno virtual e instalar dependencias
python -m pip install -r requirements.txt

# 2. Ejecutar suite de pruebas
pytest -v

# 3. Levantar servidor local de desarrollo
python run.py