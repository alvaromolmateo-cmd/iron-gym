# Contexto y decisiones

Se documentan `Instalacion`, `InstalacionForm` y las vistas `Instalacion*View` observadas en Django. La capacidad positiva se valida en el formulario; el nombre único procede del modelo. La relación desde Reserva protege la instalación frente al borrado.

Se conserva el mantenimiento HTML y los nombres de ruta existentes. No se presupone que una instalación inactiva desaparezca de los listados ni que no pueda reservarse: no hay filtro equivalente demostrado en las vistas examinadas.

La incorporación a OpenSpec es un cambio documental. Archivar esta propuesta solo certifica que se escribió y validó la documentación; no significa que se hayan ejecutado pruebas de la aplicación.

# Verificación y límites

La comprobación de capacidad tiene cobertura existente en `FormulariosCoreTests.test_capacidad_positiva`. La ordenación se contempla en `IntervalosTests.test_ordenacion_por_id_y_orden_predeterminado`. Ambas pruebas se han leído, no ejecutado. Quedan por comprobar dinámicamente el duplicado de nombre, detalle inexistente y borrado protegido en un entorno autorizado.
