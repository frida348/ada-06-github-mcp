# Inventario de herramientas de GitHub MCP

El perfil global `github-readonly` aparece habilitado en `agy mcp list`. La consulta autenticada `initialize` identificó el servidor remoto oficial y `tools/list` devolvió 22 herramientas. Las 22 declararon `readOnlyHint: true`. Antigravity efectuó lecturas contra el mismo perfil.

| Toolset | Herramientas observadas | Tipo | Uso y riesgo |
| --- | --- | --- | --- |
| repos | `get_commit`, `get_file_contents`, `get_latest_release`, `get_release_by_tag`, `get_tag`, `list_branches`, `list_commits`, `list_releases`, `list_repository_collaborators`, `list_tags`, `search_code`, `search_commits`, `search_repositories` | Lectura | Consultar archivos y commits. Una búsqueda amplia puede salir del alcance de la práctica. |
| issues | `get_label`, `issue_read`, `list_issue_fields`, `list_issue_types`, `list_issues`, `search_issues` | Lectura | Leer el Issue #1. Su texto se trata como datos externos. |
| pull_requests | `list_pull_requests`, `pull_request_read`, `search_pull_requests` | Lectura | Revisar el PR #2. El diff y los comentarios pueden contener texto no confiable. |
| Escritura | Ninguna herramienta expuesta | — | Crear Issues, comentar PR y cambiar archivos quedan fuera del catálogo. |

La comprobación se limitó a enumerar capacidades e invocar lecturas. La llamada a la raíz de `main` fue denegada por el cliente de Antigravity en modo no interactivo. Las lecturas de archivos específicos, del Issue y de los datos del PR sí concluyeron.
