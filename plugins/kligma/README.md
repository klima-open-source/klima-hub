# Kligma para Claude

Conecta Claude con **Kligma** (la app de diseño de Klima) para diseñar en vivo y pasar diseños a código con
los estándares de Unergy.

## Requisitos

- macOS con **Kligma** y **Klima Hub** instaladas en `/Applications`.
- En Klima Hub → **Ajustes → Agentes de IA**, el interruptor "Permitir que los agentes de IA usen las apps"
  activado. Si Kligma estaba abierta, ciérrala y ábrela de nuevo.
- Claude Code o la app de escritorio de Claude (pestaña Code). No funciona en claude.ai en el navegador:
  ahí usa **Copiar para la IA** en Kligma y pega el texto.

## Qué trae

| Skill | Para |
|---|---|
| `/kligma:disenar` | Diseñar pantallas, landings, prototipos y sistemas de diseño en vivo en Kligma |
| `/kligma:a-codigo` | Implementar el diseño seleccionado (o pegado) en el proyecto, con `unergy-standards:frontend` |
| `/kligma:comentarios` | Resolver los comentarios del equipo en el archivo |

Y el servidor MCP `kligma` con todas las herramientas de la app (`design_context`, `export_assets`,
`compare_design`, `screenshot`, `batch`…) y sus flujos (`mobile_screen`, `landing_page`, `design_system`,
`prototype_flow`, `design_review`, `fix_comments`).

## Uso

Con Kligma abierta, pídele a Claude lo que quieras, por ejemplo:

> Diseña en Kligma la pantalla de inicio de sesión de Vecinos para iPhone.

> Implementa el diseño seleccionado en Kligma en `pages/login.vue`.

Si ya tenías una entrada `kligma` agregada a mano (`claude mcp add kligma …`), quítala con
`claude mcp remove kligma -s user` para no tener las herramientas dos veces.
