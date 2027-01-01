## ADDED Requirements

### Requirement: Datos válidos de la instalación
El formulario SHALL permitir registrar y editar nombre único de hasta 100 caracteres, tipo existente, descripción opcional, capacidad entera mayor que cero y estado activa. Este mantenimiento permite identificar las pistas y salas del centro.

#### Scenario: Alta válida
- **WHEN** se envía nombre `Pista prueba`, un tipo existente y capacidad `1`
- **THEN** se guarda una instalación y se redirige a su edición.

#### Scenario: Capacidad no válida
- **WHEN** se envía capacidad `0`, `-1` o un valor no entero
- **THEN** se muestra un error de campo y no se guarda el alta ni la modificación.

#### Scenario: Nombre duplicado
- **WHEN** se intenta crear otra instalación con un nombre idéntico al de una existente
- **THEN** el formulario informa del duplicado y no crea otra fila.

#### Scenario: Campos obligatorios ausentes
- **WHEN** faltan nombre o tipo, o se envía un tipo inexistente
- **THEN** el formulario resulta inválido y no guarda el registro.

### Requirement: Consulta paginada y ordenación
El listado SHALL mostrar como máximo diez instalaciones por página, ordenadas por nombre y pk por defecto. Los parámetros `ordering=asc` y `ordering=desc` SHALL ordenar por id ascendente y descendente; otros valores conservan el orden por defecto. El detalle SHALL corresponder al identificador solicitado.

#### Scenario: Más de una página
- **WHEN** existen once instalaciones y se consulta la primera página
- **THEN** se muestran diez y la segunda contiene la restante.

#### Scenario: Orden explícito
- **WHEN** se consulta el listado con `ordering=desc`
- **THEN** los registros aparecen por id descendente.

#### Scenario: Identificador inexistente
- **WHEN** se solicita el detalle de una instalación inexistente
- **THEN** se devuelve 404.

### Requirement: Eliminación confirmada y dependencias
El mantenimiento SHALL solicitar confirmación antes de borrar. Cuando existan reservas que protegen la instalación, SHALL conservarla y comunicar las dependencias mediante el mixin de borrado protegido.

#### Scenario: Visitar confirmación
- **WHEN** se accede por GET a la confirmación de borrado
- **THEN** la instalación sigue existiendo.

#### Scenario: Instalación referenciada por reservas
- **WHEN** se confirma por POST el borrado de una instalación con reservas
- **THEN** la instalación permanece y se informa de sus dependencias al volver al listado.

#### Scenario: Borrado sin reservas
- **WHEN** se confirma el borrado de una instalación sin reservas
- **THEN** se elimina y se vuelve al listado; horarios y bloqueos asociados se eliminan por sus relaciones CASCADE.
