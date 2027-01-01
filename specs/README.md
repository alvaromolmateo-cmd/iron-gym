# Especificaciones de Iron Gym

Entrega de la guía de OpenSpec y GitHub Spec Kit: cuatro funcionalidades distintas, con requisitos verificables y referencias al proyecto. Fecha de revisión: 2027-01-01.

## Índice

| Herramienta | Funcionalidad | Especificación | Alcance |
| --- | --- | --- | --- |
| OpenSpec | Mantenimiento de instalaciones | [Instalaciones](openspec/specs/instalaciones/spec.md) | Comportamiento existente |
| OpenSpec | Horarios semanales | [Horarios](openspec/specs/horarios/spec.md) | Comportamiento existente |
| Spec Kit | Gestión de reservas | [Reservas](speckit/001-reservas/spec.md) | Comportamiento existente y limitaciones |
| Spec Kit | Bloqueos por mantenimiento | [Bloqueos](speckit/002-bloqueos/spec.md) | Comportamiento existente y limitaciones |

Las carpetas de cada funcionalidad contienen decisiones y tareas. [Constitution](speckit/constitution.md) recoge los principios compartidos; [proceso](proceso.md) explica la preparación y la verificación.

## Alcance y estado real

Esta entrega documenta la aplicación Django ya existente, identificada mediante inspección de modelos, formularios, vistas, rutas y pruebas. No se ha modificado `backend`, ni ejecutado su aplicación, migraciones o pruebas. La implementación Laravel de `backend-despliegue` no es el objeto de estas cuatro especificaciones; no deben interpretarse como contratos de su API.

La restricción final del usuario excluye únicamente `backend`; las demás carpetas están autorizadas. Para cumplir la práctica solo ha sido necesario añadir documentación en `specs`. Los cambios que ya había en el repositorio pertenecen al trabajo anterior y no forman parte de esta entrega.

El README raíz describe una visión futura. Aquí se especifica el mantenimiento HTML que sí tiene código: no se presupone una SPA, una API REST, permisos por rol ni un motor de disponibilidad que no se hayan demostrado. «Observado» significa revisado estáticamente, no probado en ejecución. Las tareas futuras permanecen sin marcar.

## Comparación y elección

OpenSpec me resulta adecuado para instalaciones y horarios porque ambas funciones ya existen y puedo fijar su comportamiento y gestionar después cambios pequeños mediante propuesta, delta y tareas. Su separación entre especificación vigente y cambio propuesto ayuda a no confundir una intención con una función disponible.

Spec Kit obliga a separar la necesidad del usuario, las decisiones técnicas y el trabajo pendiente. Lo elijo para reservas y bloqueos porque son funciones relacionadas con reglas de negocio que conviene razonar por separado: primero registrar cada operación y, en una evolución futura, coordinar sus conflictos. En esta práctica se usa para describir la base existente y planificar su verificación, no para afirmar que se hayan desarrollado de cero.

Las dos herramientas dejan Markdown revisable en Git. OpenSpec aporta una estructura ligera de cambios; Spec Kit ofrece historias priorizadas, principios y planificación más detallada. La elección responde al alcance de cada función.

## Organización y herramientas

La raíz de trabajo de OpenSpec es `specs/`: su estructura nativa queda en `specs/openspec/`, con dos especificaciones vigentes en `specs/openspec/specs/`. Sus propuestas documentales y deltas se conservan en `changes/archive/` tras validación y archivado.

Spec Kit se probó con su CLI en una carpeta temporal; las dos especificaciones de entrega adaptan sus plantillas oficiales a `specs/speckit/`. Esta ubicación es una organización académica, no una afirmación de que los comandos del agente detecten automáticamente esas carpetas. Para automatizar un desarrollo posterior habría que configurar el contexto de la funcionalidad en un proyecto inicializado con Spec Kit.

Fuentes consultadas: [OpenSpec](https://github.com/Fission-AI/OpenSpec), [Spec Kit](https://github.com/github/spec-kit) y [guía de inicio de Spec Kit](https://github.github.com/spec-kit/quickstart.html). Los comandos concretos usados y sus versiones se registran en [proceso](proceso.md).

## Checklist de entrega

- [x] Carpeta `specs` en la raíz y cuatro funcionalidades diferentes.
- [x] Dos especificaciones OpenSpec y dos según las plantillas de Spec Kit.
- [x] Objetivos, requisitos, criterios, errores y decisiones o tareas.
- [x] Comparación y justificación de las herramientas.
- [x] Referencias al código real y distinción entre estado actual y mejoras.
- [x] Revisar y confirmar los nuevos archivos en Git con commits descriptivos.
- [x] Publicar las especificaciones en GitHub, rama `develop`.
- [ ] Entregar el enlace por el canal del profesor y comprobar el plazo, no indicados en la guía.

El usuario revisó y aprobó la documentación antes de publicarla. Los commits separan OpenSpec, Spec Kit y el índice con el registro del proceso; solo incluyen archivos de `specs/`. Los cambios previos de `backend` quedan fuera de estos commits.

Enlace de entrega: [especificaciones en GitHub](https://github.com/alvaromolmateo-cmd/iron-gym/tree/develop/specs).
