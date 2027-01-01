# Why

El proyecto permite mantener horarios semanales, pero sus reglas deben distinguirse de un cálculo de disponibilidad que no está implementado en este mantenimiento.

# What Changes

- Documentar el horario único por instalación y día y el intervalo de apertura.
- Añadir escenarios de alta, edición, consulta y eliminación.
- Registrar explícitamente el alcance de la duración de franja.

# Capabilities

## New Capabilities

- `horarios`: contrato documental del mantenimiento semanal existente.

## Modified Capabilities

Ninguna.

# Impact

Solo documentación en `specs`, sin modificar `backend` ni implementar generación de franjas.
