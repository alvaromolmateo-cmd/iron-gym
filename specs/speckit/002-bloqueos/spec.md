# Feature Specification: Bloqueos de instalaciones

**Identificador**: 002-bloqueos. **Fecha**: 2027-01-01. **Estado**: base existente documentada; verificación dinámica pendiente. **Rama observada**: develop.

## Objetivo y contexto

Registrar cierres temporales por mantenimiento mediante instalación, inicio, fin y motivo. El alcance actual administra registros de bloqueo; no garantiza que el sistema de reservas los consulte automáticamente.

## User Scenarios & Testing

### US1 - Registrar y ajustar un cierre (P1)

Como operador quiero registrar el periodo y motivo de un cierre para mantener constancia de la indisponibilidad. Es prioritario porque sin intervalo válido el registro no describe un cierre utilizable.

**Prueba independiente**: una instalación y un bloqueo bastan, sin crear reservas.

1. **Given** una instalación, **When** envío inicio `2027-02-01 09:00`, fin `2027-02-01 10:00` y motivo `Mantenimiento`, **Then** se guarda y se redirige a la edición.
2. **Given** el mismo inicio, **When** envío fin anterior o idéntico, **Then** aparece el mensaje de intervalo inválido y no se crea el bloqueo.
3. **Given** un bloqueo válido, **When** intento editarlo con fin anterior al inicio, **Then** los valores persistidos anteriores se conservan.

### US2 - Consultar y retirar un bloqueo (P2)

Como operador quiero localizar un cierre y eliminar registros introducidos por error. Puede probarse con bloqueos preparados, sin completar US1.

1. **Given** once bloqueos, **When** consulto el listado, **Then** se muestran como máximo diez por página, primero los de inicio más reciente.
2. **Given** un bloqueo existente, **When** abro el detalle, **Then** se presenta ese registro; un id inexistente devuelve 404.
3. **Given** un bloqueo, **When** visito la confirmación de borrado, **Then** no se elimina hasta enviar el POST de confirmación, que devuelve al listado.

## Requirements

- **FR-001**: el sistema DEBE permitir alta y edición de instalación, inicio, fin, motivo y creador opcional.
- **FR-002**: las vistas de alta y edición DEBEN rechazar `fin <= inicio` mediante la validación compartida.
- **FR-003**: no DEBE persistir dos bloqueos de la misma instalación con el mismo inicio.
- **FR-004**: motivo DEBE ser obligatorio y tener como máximo 200 caracteres; instalación e instantes DEBEN ser válidos.
- **FR-005**: el sistema DEBE ofrecer listado paginado, detalle y eliminación confirmada. `ordering=asc/desc` cambia a orden por id; otro valor conserva inicio descendente y pk.

### Key Entities

`Bloqueo`: instalación, inicio y fin como fecha y hora, motivo y `creado_por`. El creador admite ausencia y se conserva el bloqueo con creador nulo al eliminar ese usuario (`SET_NULL`). Eliminar la instalación implica borrar sus bloqueos (`CASCADE`).

### Edge Cases y errores

- Un bloqueo puede cruzar la medianoche si su fin es posterior al inicio.
- Un creador vacío es válido; no hay asignación automática demostrada del usuario de sesión.
- Motivo vacío o de 201 caracteres: formulario inválido, sin guardar.
- Mismo inicio en otra instalación: no incumple la unicidad.
- Dos bloqueos parcialmente superpuestos con inicios diferentes no están prohibidos por la clave única.
- La comprobación de intervalo está en `BloqueoMixin`, no en `BloqueoForm.clean`: no se garantiza al guardar directamente mediante ORM.
- No se ha observado cancelación automática de reservas, aviso a socios ni control de conflictos con reservas.

## Success Criteria

- **SC-001**: los tres escenarios de US1 preservan exactamente la persistencia esperada.
- **SC-002**: se rechazan motivo vacío, motivo de 201 caracteres e intervalo no creciente.
- **SC-003**: la consulta y eliminación cumplen los tres escenarios de US2.

## Assumptions y trazabilidad

Se usa la interpretación de fecha y hora configurada por Django. La política de cambios de hora y permisos específicos del personal requiere un diseño adicional antes de una ampliación; no se inventa una zona horaria o control de rol.

Fuentes: [modelo](../../../backend/core/models.py) `Bloqueo`, [formulario](../../../backend/core/forms.py) `BloqueoForm`, [mixin](../../../backend/core/mixins.py) `BloqueoMixin`, [vistas](../../../backend/core/views.py) `Bloqueo*View`, [rutas](../../../backend/irongym/urls.py) `bloqueo_*`, [prueba existente](../../../backend/core/tests.py) `test_bloqueo_creacion_y_actualizacion`.

Decisiones: [plan](plan.md). Seguimiento: [tareas](tasks.md). La prueba citada no se ha ejecutado en esta entrega.
