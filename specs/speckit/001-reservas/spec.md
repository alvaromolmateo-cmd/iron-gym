# Feature Specification: Gestión de reservas

**Identificador**: 001-reservas. **Fecha**: 2027-01-01. **Estado**: base existente documentada; verificación dinámica pendiente. **Rama de trabajo observada**: develop; no se ha creado una rama de implementación.

## Objetivo y contexto

Registrar qué usuario ocupa una instalación, en qué fecha y horario y con qué estado. El alcance es el CRUD HTML de `Reserva`, no una reserva autónoma del socio ni un motor completo contra solapamientos.

## User Scenarios & Testing

### US1 - Registrar y corregir una reserva (P1)

Como operador del mantenimiento quiero registrar una reserva y corregir su horario. Es prioritario porque constituye el dato principal de ocupación.

**Prueba independiente**: preparar un usuario, una instalación y un estado válidos; crear y editar una reserva sin necesitar bloqueos.

1. **Given** esos datos, **When** envío fecha `2027-02-01`, inicio `09:00` y fin `10:00`, **Then** se guarda una reserva y se redirige a su edición.
2. **Given** una reserva válida, **When** cambio el fin a `09:00` manteniendo inicio `09:00`, **Then** aparece un error y no se guarda el cambio.
3. **Given** una reserva a las `09:00` de la misma instalación y fecha, **When** intento otra con el mismo inicio, **Then** el formulario informa del duplicado y no crea otra fila.

### US2 - Consultar y eliminar una reserva (P2)

Como operador quiero localizar una reserva y eliminar un registro incorrecto. Se puede comprobar con una reserva preparada, independientemente de US1.

1. **Given** once reservas, **When** consulto el listado, **Then** hay como máximo diez registros por página.
2. **Given** una reserva, **When** abro su detalle, **Then** se presenta ese registro; con un identificador inexistente se obtiene 404.
3. **Given** una reserva, **When** abro la confirmación de borrado por GET, **Then** sigue existiendo; al confirmar por POST se elimina y se vuelve al listado.

## Requirements

- **FR-001**: el sistema DEBE permitir crear y actualizar usuario, instalación, fecha, inicio, fin y estado; la fecha de creación es automática.
- **FR-002**: el formulario DEBE rechazar fin menor o igual al inicio y campos obligatorios ausentes.
- **FR-003**: no DEBE persistir dos reservas con igual instalación, fecha y hora de inicio. Esta unicidad también afecta a estados que representen cancelación.
- **FR-004**: el listado DEBE ordenar por fecha descendente, hora de inicio y clave primaria; `ordering=asc` y `ordering=desc` ordenan por id. Otros valores mantienen el orden predeterminado.
- **FR-005**: el mantenimiento DEBE incluir listado, detalle, alta, edición y confirmación de borrado.

### Key Entities

`Reserva`: usuario, instalación, fecha, hora_inicio, hora_fin, estado y fecha_creacion. `EstadoReserva` es un catálogo relacionado, no una enumeración fija. Usuario e instalación deben existir.

### Edge Cases y errores

- Inicio igual al fin o posterior: error de formulario, sin persistencia.
- Campos vacíos o referencia no válida: formulario inválido, sin guardar.
- Mismo inicio en otra instalación o fecha: no viola la unicidad indicada.
- Intervalos `09:00–10:00` y `09:30–10:30`: la unicidad NO evita este solapamiento; no se promete su rechazo.
- No se ha observado control de fecha pasada, apertura semanal, instalación inactiva ni conflicto con bloqueos en `ReservaForm`.
- Un error de red no debe interpretarse como reserva confirmada. La recuperación de reintentos y concurrencia requiere diseño futuro; no se garantiza idempotencia.

## Success Criteria

- **SC-001**: los tres escenarios de US1 producen exactamente los resultados descritos.
- **SC-002**: los tres escenarios de US2 conservan o eliminan el registro según corresponda.
- **SC-003**: ninguna de las entradas inválidas de FR-002 genera una nueva reserva.

## Assumptions y trazabilidad

Se dispone de catálogos y usuarios de prueba. Los criterios se refieren al mantenimiento existente, sin atribuir aislamiento por propietario o autorización de personal a estas vistas.

Fuentes: [modelo](../../../backend/core/models.py) `Reserva`, [formulario](../../../backend/core/forms.py) `ReservaForm.clean`, [vistas](../../../backend/core/views.py) `Reserva*View`, [rutas](../../../backend/irongym/urls.py) `reserva_*`, [pruebas existentes](../../../backend/core/tests.py) `test_intervalo_reserva` y `test_campos_ausentes_no_provocan_excepcion`.

Decisiones y comprobación: [plan](plan.md), [tareas](tasks.md). Las pruebas citadas se han leído, no ejecutado.
