# Constitución de las especificaciones de Iron Gym

Versión 1.0.0. Adoptada el 2027-01-01 para esta entrega documental.

1. **Fidelidad al proyecto.** Cada requisito vigente debe citar modelos, formularios, vistas o rutas existentes. Una mejora no implementada se etiqueta como futura.
2. **Límite de trabajo.** No modificar `backend`. Las tareas que requieran modificarlo quedan pendientes para una fase autorizada por el usuario.
3. **Datos coherentes.** Las referencias deben existir y los intervalos terminar después de empezar. Distinguir las validaciones del formulario o vista de las restricciones de la base de datos.
4. **Criterios comprobables.** Cada historia incluye datos de entrada y resultado esperado. No declarar pruebas superadas sin haberlas ejecutado.
5. **Separación de responsabilidades.** La especificación describe qué y por qué; el plan describe cómo; las tareas representan trabajo comprobado o pendiente.
6. **Cambios revisables.** Mantener documentación en Markdown, referencias relativas y commits acotados. Conservar los cambios previos del usuario.

## Gobierno

Una modificación de requisitos debe actualizar conjuntamente la especificación, el plan y las tareas. Cambiar el alcance requiere anotar el motivo y revisar los criterios de aceptación. No considerar cerrada una evolución funcional por haber terminado su documentación.
