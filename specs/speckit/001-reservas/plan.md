# Plan técnico: reservas

## Contexto técnico

La base existente utiliza Django, `ModelForm`, vistas genéricas y plantillas HTML. `Reserva` se relaciona con el usuario configurado, `Instalacion` y `EstadoReserva`. No se añade API ni dependencia frontend para documentar este comportamiento.

## Constitution Check

Los requisitos se apoyan en archivos existentes. No se modifica `backend`; toda ejecución o ampliación allí queda pendiente. Los solapamientos completos están fuera de la base especificada.

## Decisiones

- Mantener la validación `hora_fin > hora_inicio` en el formulario para alta y edición.
- Documentar la unicidad `(instalacion, fecha, hora_inicio)` como protección exacta, sin confundirla con detección de intervalos superpuestos.
- Usar los nombres `reserva_list`, `reserva_detail`, `reserva_create`, `reserva_update` y `reserva_delete`; no inventar rutas REST.
- La eliminación es física en el CRUD; cambiar el estado no equivale a borrar ni libera la clave única.

## Verificación prevista

En una futura fase autorizada, ejecutar las pruebas existentes en una base aislada y añadir cobertura para duplicados, edición, paginación y borrado. Usar un usuario y catálogos propios de prueba. Comprobar el número de filas después de cada entrada inválida.

## Riesgos y evolución futura

Un producto de reservas completo requiere reglas adicionales para solapamientos, bloqueos, horarios, autorización y concurrencia. Antes de implementarlas se debe acordar el tratamiento de cancelaciones y de intervalos contiguos. Estas reglas no se incorporan a FR-001–FR-005 como si ya existieran.
