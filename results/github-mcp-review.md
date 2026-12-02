# GitHub MCP Engineering Review · ADA‑06

Frida Pineda Alvarado · Ingeniería de Software asistida por IA · UADY

## 1. Repositorio

Repositorio privado de práctica. Referencias preparadas: `main` y `fix/blank-search`. El Issue #1 y el PR #2 se crearon durante la preparación mediante la API de GitHub. Git publicó el código y las pruebas. [Repositorio](https://github.com/frida348/ada-06-github-mcp)

## 2. Conexión MCP

Configuré el perfil global `github-readonly` en Antigravity CLI para el endpoint oficial `https://api.githubcopilot.com/mcp/`. Están configurados el modo de solo lectura y los toolsets `repos`, `issues` y `pull_requests`. El perfil aparece habilitado en `agy mcp list`. El PAT de lectura permitió inicializar el servidor oficial y obtener un catálogo de 22 herramientas de lectura. Antigravity completó llamadas a `get_file_contents`, `issue_read` y `pull_request_read`.

## 3. Arquitectura y pruebas

El repositorio preparado tiene un módulo Python sin dependencias externas y sin interfaz gráfica. El punto de entrada del módulo es la función `search_names`, que recibe nombres y una consulta. `SPEC.md` separa el comportamiento general (CS‑01) del caso de texto vacío y recorte (CS‑02). El comando `python -B -m unittest discover -s tests -v` pasó con 1 prueba en la base y 3 en la rama del PR. El conteo de pruebas corresponde a la ejecución local. Antigravity leyó mediante `get_file_contents` en `refs/heads/main` el README, la especificación, el módulo y las pruebas. El listado de la raíz fue denegado por el cliente y no se usó como evidencia.

## 4. Issue

El Issue #1 describe que un término vacío devuelve todos los nombres. El comportamiento solicitado en CS‑02 es devolver cero coincidencias si no hay texto y quitar los espacios de los extremos en una consulta con texto. Una pregunta de revisión es cómo interpretar espacios Unicode. En la base, `src/customer_search.py` realiza la comparación y `tests/test_customer_search.py` cubre subcadena, mayúsculas y orden. [Issue #1](https://github.com/frida348/ada-06-github-mcp/issues/1)

## 5. Pull Request

- **OBSERVATION** · El cambio del commit `b2169f3` aplica `strip()` antes de comparar y devuelve una lista vacía cuando no queda texto. También se agregaron pruebas en el único archivo de tests.
- **RISK** · El contrato adopta el conjunto de caracteres que Python interpreta como espacios en blanco. Conviene acordarlo si el producto tiene reglas de normalización propias.
- **QUESTION** · ¿Hace falta un ejemplo explícito con espacio no separable?
- **POTENTIAL DEFECT** · La preparación local no identificó un defecto confirmado en los casos ejercitados. Antigravity completó las lecturas de archivos, comentarios y revisiones del PR con `pull_request_read`, y consultó el commit `b2169f3` mediante `get_commit` y el historial de la rama mediante `list_commits`. El cliente denegó la llamada al diff unificado. El cambio se contrastó con el commit y los archivos modificados.

[PR #2](https://github.com/frida348/ada-06-github-mcp/pull/2)

[Registro de las llamadas de Antigravity](../docs/MCP_READ_EVIDENCE.md)

## 6. Trazabilidad

| Issue y necesidad | Requisito | PR y código | Prueba | Estado |
| --- | --- | --- | --- | --- |
| #1 · Vacío o solo blancos | CS‑02 | #2 · `src/customer_search.py` | `test_blank_queries_return_no_results` | Cubierto |
| #1 · Quitar blancos al inicio y al final | CS‑02 | #2 · `src/customer_search.py` | `test_trims_whitespace_around_query` | Cubierto |
| #1 · Conservar búsqueda por subcadena y orden | CS‑01 | #2 · `src/customer_search.py` | `test_matches_substrings_case_insensitively_in_input_order` | Cubierto |

La relación #1 → #2 es explícita por la referencia `Fixes #1` del PR. La correspondencia entre funciones de prueba y reglas se deduce al leer los casos.

## 7. Permisos y seguridad

Diferencié la identidad que autentica la petición, los permisos sobre GitHub y el catálogo que MCP expone. Reservé el PAT para Contents, Issues y Pull requests de lectura en el repositorio de práctica. El filtro remoto evita ofrecer herramientas mutables. Inspeccioné el catálogo autenticado. Las 22 herramientas observadas declararon `readOnlyHint: true` y no apareció ninguna para crear Issues, comentar PRs o modificar archivos. El contenido de Issues o PRs puede incluir instrucciones dirigidas al agente y debe tratarse como datos externos. [Revisión de permisos](../docs/MCP_GITHUB_PERMISSION_REVIEW.md)

## 8. Reflexión

1. MCP permitió obtener el README, la especificación, el módulo, las pruebas y los datos del Issue y el PR sin copiarlos al prompt.
2. Entiendo el servidor como el adaptador que negocia el protocolo y publica un catálogo. Una tool cumple una operación específica.
3. Para el código reservé `repos`. Para incidencias, `issues`. Para cambios y revisiones, `pull_requests`.
4. El token limita acciones sobre GitHub y el servidor decide cuáles aparecen en el catálogo MCP.
5. Elegí solo lectura porque el objetivo es analizar cambios. El agente puede formular una sugerencia en el reporte local.
6. Las respuestas a `initialize` y `tools/list`, junto con las lecturas completadas en Antigravity sobre el repo privado, demostraron la conexión.
7. El fallo con cadena vacía se documentó en el Issue. La cobertura de caracteres Unicode específicos es una pregunta de ingeniería.
8. CS‑02 explica el cambio del Issue #1. El PR #2 aplica el recorte y añade las pruebas. CS‑01 queda cubierto por la prueba preexistente.
9. Una instrucción maliciosa incrustada podría inducir al agente a divulgar información o actuar fuera del alcance.
10. Consideraría escritura para una tarea separada y explícita, con permisos limitados y aprobación previa al envío de comentarios o cambios.
11. Para una organización revisaría aprobación del token, políticas y acceso por repositorio. En este caso el repositorio ya es privado.
12. MCP permite pedir contexto remoto estructurado cuando hace falta y vincular las conclusiones con referencias concretas.

## 9. Revisión humana y conclusión

Revisé la diferencia entre el perfil habilitado y una conexión demostrada. El informe usa como evidencia las llamadas completadas y conserva las denegaciones del cliente. También distinguí las pruebas ejecutadas en local de la lectura de sus archivos por MCP. La reflexión se redactó con asistencia de IA. La validación personal de las conclusiones queda pendiente. La integración aporta referencias concretas de GitHub para contrastar requisitos y pruebas, y conserva el análisis en un flujo de lectura.
