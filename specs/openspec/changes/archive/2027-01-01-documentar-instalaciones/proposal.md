# Why

El mantenimiento de instalaciones ya tiene código, pero carece de un contrato escrito que distinga sus validaciones y sus límites. Esta propuesta añade documentación sin cambiar la aplicación.

# What Changes

- Establecer una especificación base del CRUD, capacidad, nombre único y borrado protegido.
- Añadir escenarios comprobables y referencias a los archivos existentes.
- Registrar limitaciones y verificación dinámica pendiente.

# Capabilities

## New Capabilities

- `instalaciones`: documentación del mantenimiento existente, no implementación de una función nueva.

## Modified Capabilities

Ninguna.

# Impact

Solo Markdown en `specs`. No se modifica `backend`, sus datos ni los cambios previos del usuario.
