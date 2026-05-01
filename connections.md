# Connections

Registro de cada sistema que tu AIOS puede alcanzar. Rellena según vayas conectando herramientas.

| # | Dominio | Herramienta | Mecanismo | Auth | Última revisión |
|---|---|---|---|---|---|
| 1 | Facturación / Ingresos | [Tu software de facturación] | export | — | — |
| 2 | CRM / Clientes | [Tu CRM o gestor de clientes] | export | — | — |
| 3 | Calendario | Google Calendar | mcp / not yet connected | — | — |
| 4 | Comunicación | Gmail + WhatsApp Business | mcp / not yet connected | — | — |
| 5 | Tareas / Incidencias | Google Sheets | mcp / not yet connected | — | — |
| 6 | Reuniones | [Tu sistema, si existe] | not yet connected | — | — |
| 7 | Archivos / Conocimiento | Google Drive | mcp / not yet connected | — | — |
| 8 | Interfaz móvil | Telegram Bot | key+ref | ✅ .env configurado | [fecha] |

**Opciones de mecanismo:** `mcp` (servidor MCP), `script` (Python/Bash contra una API, en `scripts/`), `export` (volcado CSV/JSON), `key+ref` (clave en `.env` + guía en `references/`), `not yet connected`.

## Notas

- Añade una fila cada vez que conectes un nuevo sistema.
- Guarda `references/{herramienta}-api.md` con endpoints, auth y consultas frecuentes — investigado una vez, guardado para siempre.
