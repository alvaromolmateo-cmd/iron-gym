# horarios Specification

## Purpose

Documentar la apertura semanal de cada instalación y las validaciones del mantenimiento existente, diferenciándolo de la generación de franjas disponibles. Estado: observado mediante revisión estática, sin ejecutar la aplicación.

## Trazabilidad y decisiones

Fuentes: [modelos](../../../../backend/core/models.py) `Horario` y `DiaSemana`, [formulario](../../../../backend/core/forms.py) `HorarioForm`, [mixin](../../../../backend/core/mixins.py) `HorarioMixin`, [vistas](../../../../backend/core/views.py) `Horario*View` y [rutas](../../../../backend/irongym/urls.py) `horario_*`.

La duración por defecto es 60 minutos. No se ha observado una regla adicional para exigir duración estrictamente positiva o divisibilidad del intervalo. Apertura y cierre son horas del mismo día: un horario de 22:00 a 02:00 no supera la validación. La comprobación de intervalo vive en las vistas, no en un `clean` del modelo.

Decisiones y verificaciones pendientes: [diseño](../../changes/archive/2027-01-01-documentar-horarios/design.md). Trabajo documental completado: [tareas](../../changes/archive/2027-01-01-documentar-horarios/tasks.md).

Los escenarios son criterios comprobables, no pruebas que se hayan ejecutado en esta entrega.

## Requirements

### Requirement: Horario semanal por instalación
El sistema SHALL permitir crear y editar instalación, día del catálogo, hora de apertura, hora de cierre y duración de franja en minutos. SHALL existir como máximo un horario por instalación y día de la semana. El objetivo es registrar la apertura semanal, no calcular automáticamente la disponibilidad.

#### Scenario: Alta de horario
- **WHEN** se envía una instalación existente, un día válido sin horario previo, apertura `09:00`, cierre `10:00` y duración `60`
- **THEN** se guarda el horario y se redirige a su edición.

#### Scenario: Duplicado de instalación y día
- **WHEN** se intenta crear otro horario para la misma instalación y día
- **THEN** el formulario informa del duplicado y no se guarda otra fila.

#### Scenario: Otra instalación
- **WHEN** se crea el mismo día y horario para otra instalación sin horario previo ese día
- **THEN** la unicidad no impide guardarlo.

#### Scenario: Referencias inválidas
- **WHEN** falta instalación o día, o su identificador no existe
- **THEN** el formulario rechaza la entrada y no guarda el horario.

### Requirement: Intervalo de apertura válido
Las vistas de alta y edición SHALL rechazar una hora de cierre menor o igual a la hora de apertura, mostrando el mensaje de validación y conservando los valores persistidos anteriores si se trata de una edición.

#### Scenario: Cierre igual a apertura
- **WHEN** se envía apertura `09:00` y cierre `09:00`
- **THEN** aparece el error de cierre posterior a apertura y no se guarda.

#### Scenario: Edición inválida
- **WHEN** un horario `09:00–10:00` se edita con cierre `08:00`
- **THEN** se informa del error y el horario persistido sigue siendo `09:00–10:00`.

#### Scenario: Edición válida
- **WHEN** un horario `09:00–10:00` se edita con cierre `11:00`
- **THEN** se conserva el nuevo cierre y se redirige a la edición.

### Requirement: Consulta y eliminación
El listado SHALL paginar diez horarios, ordenados por nombre de instalación, día y pk. `ordering=asc/desc` SHALL ordenar por id; otro valor conserva el orden predeterminado. El sistema SHALL ofrecer detalle y borrado con confirmación.

#### Scenario: Consulta paginada
- **WHEN** existen once horarios y se abre el listado
- **THEN** la primera página muestra diez y la segunda el restante.

#### Scenario: Detalle inexistente
- **WHEN** se solicita el detalle de un horario inexistente
- **THEN** se obtiene 404.

#### Scenario: Confirmar eliminación
- **WHEN** se visita por GET la confirmación y después se confirma por POST
- **THEN** el GET conserva el horario y el POST lo elimina y redirige al listado.
