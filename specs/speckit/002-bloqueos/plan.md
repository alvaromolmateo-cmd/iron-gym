# Plan técnico: bloqueos

## Contexto técnico

La implementación utiliza el modelo Django `Bloqueo`, un `ModelForm` y vistas genéricas. La validación temporal se comparte mediante `BloqueoMixin`. Las rutas existentes son `bloqueo_list`, `bloqueo_detail`, `bloqueo_create`, `bloqueo_update` y `bloqueo_delete`.

## Constitution Check

Se documenta código observado sin modificar `backend`. No se afirma que el registro de un bloqueo impida por sí solo nuevas reservas. La verificación dinámica queda pendiente.

## Decisiones

- Mantener inicio y fin como instantes completos para permitir cierres de varios días.
- Distinguir la validación temporal en las vistas de la unicidad `(instalacion, inicio)` en el modelo.
- Documentar `creado_por` como opcional; exigir un autor automático sería un cambio futuro.
- Mantener listado y detalle como HTML. No añadir contratos de API inexistentes.

## Verificación prevista

En un entorno autorizado y aislado, ejecutar el test existente y verificar cruce de medianoche, creador vacío, motivo de 200/201 caracteres y duplicados. Probar alta y edición por separado, conservando el valor original tras un intento inválido. Revisar paginación y confirmación GET/POST.

## Riesgos y evolución futura

Para integrar bloqueos y reservas habrá que decidir si rechazar un cierre con reservas previas, reubicarlas o cancelarlas, además de incorporar autorización y avisos. Estos cambios requieren una nueva especificación de cambio; no forman parte del mantenimiento aquí descrito.
