# Contexto y decisiones

`Horario` relaciona una instalación con `DiaSemana`, un catálogo y no una enumeración hardcodeada. Su unicidad se define por `(instalacion, dia_semana)`. `HorarioMixin` comprueba cierre posterior a apertura en las vistas de alta y edición.

`duracion_franja` es un `PositiveIntegerField` con valor por defecto 60. No se ha observado una regla adicional que exija un valor estrictamente positivo o que divida exactamente el intervalo. Por ello, la especificación no promete esas validaciones ni generación de franjas. Un cierre después de medianoche no se representa con este modelo de horas del mismo día.

# Verificación y límites

`IntervalosTests.test_horario_creacion_y_actualizacion` cubre cierres inválidos y cambios válidos en el código de pruebas leído. No se ejecutó. La unicidad, paginación, eliminación y referencias inválidas requieren comprobación dinámica futura en un entorno autorizado.

El archivado de esta propuesta únicamente integra el contrato documental, sin certificar comportamiento mediante ejecución.
