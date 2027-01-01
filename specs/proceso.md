# Registro de preparación y revisión

## Alcance de la práctica

Se revisaron las 15 páginas de la guía facilitada. La entrega exige `specs/openspec/`, `specs/speckit/`, cuatro especificaciones y un README con comparación. La guía permite elegir funcionalidades implementables o justificadas; aquí se documenta la base existente sin modificar `backend`, siguiendo la restricción del usuario.

## Fuentes y versiones

- [README oficial de OpenSpec](https://github.com/Fission-AI/OpenSpec): consultado antes de ejecutar el CLI.
- [README oficial de Spec Kit](https://github.com/github/spec-kit) y [quickstart](https://github.github.com/spec-kit/quickstart.html): consultados antes de inicializar.
- OpenSpec ejecutado: **2.5.0**.
- Specify CLI ejecutado: **1.5.1**, con Python 3.13.14.

Las versiones quedan fijadas en los comandos de reproducción para evitar cambios inesperados. La sintaxis de comandos del agente depende de su integración y no se debe confundir con comandos de terminal.

## Prueba mínima fuera del proyecto

Se creó un laboratorio temporal externo al repositorio. Spec Kit se inicializó allí con integración Codex y scripts Python. Se inspeccionaron `.specify/templates/spec-template.md` y la estructura creada: `memory`, `scripts`, `templates`, `workflows` e `integrations`, además de las habilidades del agente.

El primer intento de Specify apuntó a un directorio ya creado y fue rechazado por conflicto; se corrigió inicializando un subdirectorio nuevo. La inicialización posterior terminó correctamente. No se ejecutaron las habilidades generadas como si fueran programas de terminal.

OpenSpec también se inicializó en un proyecto temporal con `--tools none`, lo que creó su estructura y configuración sin instalar habilidades globales. Posteriormente se inicializó en `specs` para que su directorio nativo quedase dentro de la ubicación exigida por el PDF.

Comandos equivalentes en PowerShell (ejecutar sobre directorios de prueba nuevos):

```powershell
$laboratorio = Join-Path $env:TEMP ('iron-gym-spec-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $laboratorio | Out-Null
uvx --from specify-cli==1.5.1 specify init (Join-Path $laboratorio 'speckit') --integration codex --script py --ignore-agent-tools --non-interactive
$env:OPENSPEC_TELEMETRY = '0'
npx --yes @fission-ai/openspec@2.5.0 init (Join-Path $laboratorio 'open-demo') --tools none --no-animation
```

## Aplicación a Iron Gym

1. Se identificaron cuatro funcionalidades a partir del código y de las pruebas previamente inspeccionadas, sin ejecutar la aplicación.
2. Se adaptó el formato de Spec Kit a dos carpetas de entrega con `spec.md`, `plan.md` y `tasks.md`, más una constitución compartida. Esta adaptación manual no instala Spec Kit en la raíz ni ejecuta sus flujos automáticos.
3. En OpenSpec se escribieron dos propuestas documentales con diseño, tareas y deltas `ADDED Requirements`.
4. Se validaron ambos cambios con `validate --all --strict --no-interactive`: **2 aprobados, 0 fallidos**.
5. Se archivaron mediante `archive documentar-instalaciones --yes` y `archive documentar-horarios --yes`. El CLI integró tres requisitos por funcionalidad y conservó las propuestas y deltas en `changes/archive/2027-01-01-*`.
6. Se completó el propósito de las especificaciones generado por el archivado y se añadieron referencias al código y límites de alcance.

Los deltas archivados son el historial documental de las mismas dos funcionalidades; no son especificaciones adicionales que eleven el total de la entrega.

## Reproducir la validación documental

Desde la raíz del repositorio:

```powershell
Push-Location specs
try {
    $env:OPENSPEC_TELEMETRY = '0'
    npx --yes @fission-ai/openspec@2.5.0 validate --all --strict --no-interactive
    npx --yes @fission-ai/openspec@2.5.0 validate --archived --no-interactive
} finally {
    Pop-Location
}
```

La validación de OpenSpec comprueba la estructura documental, no el funcionamiento de Django. Spec Kit se revisa aquí por contenido: historias priorizadas, requisitos numerados, escenarios concretos, resultados medibles, plan y tareas. No se atribuye al CLI una validación automática de esos criterios.

## Trabajo pendiente para la entrega externa

Verificación final: las dos especificaciones OpenSpec superaron la validación estricta y los dos cambios archivados superaron la comprobación de tareas completas. Se revisaron 19 documentos Markdown: cuatro especificaciones principales, enlaces locales existentes y ningún marcador pendiente. Se compararon por SHA-256 los 264 archivos de `backend` con el inventario tomado durante la revisión inicial: sin diferencias. El estado de Git conserva los cambios previos y solo añade `specs/` como resultado de este trabajo.

Las pruebas funcionales de la aplicación no se ejecutaron. Tras la revisión del usuario y su autorización expresa, se confirmaron y publicaron en `origin/develop` los commits `e9afdea` (OpenSpec) y `c80bf09` (Spec Kit), exclusivamente con archivos de `specs/`. El índice y este registro se incorporan en un tercer commit documental. Los cambios previos de `backend` permanecen sin incluir.

Enlace para entregar: https://github.com/alvaromolmateo-cmd/iron-gym/tree/develop/specs. Queda pendiente enviar el enlace por el canal concreto del profesor, que no se ha indicado, y comprobar la fecha límite.
