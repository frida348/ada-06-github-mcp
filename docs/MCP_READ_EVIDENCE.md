# Evidencia de lecturas MCP · 2026-12-02

Resumen de eventos de Antigravity CLI para el servidor `github-readonly`. La verificación del catálogo se documenta en el inventario. Las sesiones en modo no interactivo registraron las llamadas, con una denegación cada una, y no generaron una respuesta final en prosa.

## Lectura de archivos, Issue y PR

Sesión Antigravity: `46cd9ee4-5ab1-4119-9f15-19061a977f48`.

| Herramienta | Parámetros de lectura | Estado del cliente |
| --- | --- | --- |
| `get_file_contents` | `{"owner":"frida348","path":"","ref":"refs/heads/main","repo":"ada-06-github-mcp"}` | Denegada en modo no interactivo |
| `get_file_contents` | `{"owner":"frida348","path":"README.md","ref":"refs/heads/main","repo":"ada-06-github-mcp"}` | Completada |
| `get_file_contents` | `{"owner":"frida348","path":"SPEC.md","ref":"refs/heads/main","repo":"ada-06-github-mcp"}` | Completada |
| `get_file_contents` | `{"owner":"frida348","path":"src/customer_search.py","ref":"refs/heads/main","repo":"ada-06-github-mcp"}` | Completada |
| `get_file_contents` | `{"owner":"frida348","path":"tests/test_customer_search.py","ref":"refs/heads/main","repo":"ada-06-github-mcp"}` | Completada |
| `issue_read` | `{"issue_number":1,"method":"get","owner":"frida348","repo":"ada-06-github-mcp"}` | Completada |
| `pull_request_read` | `{"method":"get","owner":"frida348","pullNumber":2,"repo":"ada-06-github-mcp"}` | Completada |

## Archivos cambiados, revisiones y commits

Sesión Antigravity: `f0239408-83c1-4faf-b624-9823dfaff59f`.

| Herramienta | Parámetros de lectura | Estado del cliente |
| --- | --- | --- |
| `pull_request_read` | `{"method":"get_diff","owner":"frida348","pullNumber":2,"repo":"ada-06-github-mcp"}` | Denegada en modo no interactivo |
| `pull_request_read` | `{"method":"get_files","owner":"frida348","pullNumber":2,"repo":"ada-06-github-mcp"}` | Completada |
| `pull_request_read` | `{"method":"get_review_comments","owner":"frida348","pullNumber":2,"repo":"ada-06-github-mcp"}` | Completada |
| `pull_request_read` | `{"method":"get_reviews","owner":"frida348","pullNumber":2,"repo":"ada-06-github-mcp"}` | Completada |
| `get_commit` | `{"detail":"full_patch","owner":"frida348","repo":"ada-06-github-mcp","sha":"b2169f3"}` | Completada |
| `list_commits` | `{"owner":"frida348","repo":"ada-06-github-mcp","sha":"fix/blank-search"}` | Completada |
