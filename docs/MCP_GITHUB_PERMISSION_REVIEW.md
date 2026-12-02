# Revisión de permisos · ADA‑06

## Capas de control

1. **Autenticación.** El encabezado Authorization presenta el PAT a GitHub. La cuenta que crea el token es frida348.
2. **Autorización.** El PAT fine-grained se configura para un repositorio seleccionado y permisos de lectura específicos sobre sus recursos privados.
3. **Exposición y política MCP.** El servidor remoto recibe `X-MCP-Readonly: true` y `X-MCP-Toolsets: repos,issues,pull_requests`. La primera opción elimina herramientas mutables. La segunda limita los grupos ofrecidos. La política de la práctica restringe las consultas al repositorio designado.

| Capacidad | Necesaria | Acceso previsto | Control y decisión |
| --- | --- | --- | --- |
| Leer archivos y especificación | Sí | Sí | Contents: Read-only y repos. Conservar. |
| Leer Issues | Sí | Sí | Issues: Read-only e issues. Conservar. |
| Leer PR, diff y comentarios de revisión | Sí | Sí | Pull requests: Read-only y pull_requests. Conservar. |
| Leer metadatos del repositorio | Sí | Sí | Metadata: Read-only requerido por GitHub. Conservar. |
| Crear o modificar Issues | No | Bloqueado | Issues de lectura y filtro MCP. |
| Comentar un PR | No | Bloqueado | Permisos del PAT de lectura y filtro MCP. |
| Modificar archivos o referencias | No | Bloqueado | Contents de lectura y filtro MCP. |
| Leer otros repositorios privados | No | Fuera del alcance del PAT | Seleccionar solo el repositorio del ADA. El contenido público puede tener reglas de acceso distintas. |

## Riesgos

| Riesgo | Ejemplo | Mitigación |
| --- | --- | --- |
| Permisos excesivos | Conceder escritura o seleccionar todos los repositorios. | PAT fine-grained de lectura, un repositorio privado y vencimiento corto. |
| Fuga de credenciales | El token queda en un commit, captura o registro. | Configuración global, exclusión de archivos con credenciales y revocación si se divulga. |
| Prompt injection | Un comentario pide ignorar el encargo y publicar datos. | Tratar el contenido remoto como datos y mantener herramientas y PAT en lectura. |
| Herramientas innecesarias | Exponer administración, Actions o seguridad. | Limitar la sesión a repos, issues y pull_requests. |
| Confusión de alcance | Consultar un repositorio con nombre similar. | Especificar frida348/ada-06-github-mcp en las consultas. |

**Lockdown Mode.** En repositorios públicos, GitHub MCP puede filtrar contenido originado por autores sin acceso de push, con excepciones para colaboradores sobre su contenido y bots de confianza. Es una mitigación best-effort. Los repositorios privados quedan fuera del filtro y la credencial conserva sus permisos, por lo que la frontera de autorización sigue dependiendo de GitHub y del PAT.

- [Configuración oficial del servidor y Lockdown Mode](https://github.com/github/github-mcp-server/blob/main/docs/server-configuration.md)
- [Permisos para tokens fine-grained](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens)
- [MCP en Google Antigravity](https://antigravity.google/docs/mcp)
