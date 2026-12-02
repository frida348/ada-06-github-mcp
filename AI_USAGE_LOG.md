# AI Usage Log · ADA‑06

Fecha de las cuatro entradas: 2026-12-02. Herramienta: Codex / GPT‑6.

## 1. Configuración MCP

**Objetivo:** Preparar el perfil global de Antigravity para GitHub MCP oficial con el mínimo de herramientas.
**Contribución:** Codex configuró el endpoint remoto y los encabezados de solo lectura y toolsets. Comprobó el registro mediante `agy mcp list`.
**Decisión documentada:** Usar un PAT fine-grained, con lectura sobre un solo repositorio y vencimiento corto. El indicador del cliente acredita el perfil configurado.
**Impacto:** Inventario de herramientas y sección de conexión. La estudiante guardó el PAT en el perfil local y confirmó su disponibilidad. La autenticación se comprobó con `initialize` y las lecturas en Antigravity.

## 2. Preparación y análisis del repositorio

**Objetivo:** Preparar un repositorio con código, documentación y pruebas, siguiendo el requisito de obtener posteriormente el contexto remoto solo por MCP.
**Contribución:** Codex creó un ejemplo Python, documentó CS‑01 y CS‑02 y ejecutó la prueba base.
**Decisión documentada:** Usar una función pequeña sin dependencias para poder relacionar el comportamiento con una prueba concreta.
**Impacto:** `SPEC.md`, módulo, prueba y sección de arquitectura. Antigravity leyó el README, la especificación, el código y las pruebas con `get_file_contents`. El cliente denegó la lectura de la raíz.

## 3. Issue y PR

**Objetivo:** Preparar un cambio rastreable desde la descripción del problema hasta una prueba de regresión.
**Contribución:** Codex creó el Issue y el PR por separado de MCP. Ejecutó tres pruebas en la rama del cambio.
**Decisión documentada:** Mantener la coincidencia parcial y el orden de entrada mientras se corrige el tratamiento de las consultas en blanco.
**Impacto:** Issue #1, PR #2 y trazabilidad. Las llamadas `issue_read` y `pull_request_read` obtuvieron el Issue y los datos del PR. Antigravity también registró lecturas completadas de archivos, revisiones y commits y una denegación del diff unificado. Consulté los eventos de la CLI para dejar constancia de esa diferencia.

## 4. Permisos y seguridad

**Objetivo:** Contrastar autenticación, autorización y catálogo del servidor, e investigar Lockdown Mode.
**Contribución:** Codex consultó la documentación oficial de GitHub y explicó el alcance del filtrado de contenido público.
**Decisión documentada:** Mantener el repositorio privado y limitar la exposición a tres toolsets. Verificar la frontera por inventario, sin intentar escribir.
**Impacto:** Revisión de permisos y riesgos. El catálogo autenticado devolvió 22 herramientas de lectura. La revisión personal del informe queda pendiente.
