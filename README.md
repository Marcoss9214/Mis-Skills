# Mis skills de Claude Code

Skills de [open-higgsfield-skills](https://github.com/mojomast/open-higgsfield-skills) (licencia MIT, ver LICENSE y NOTICE) en `.claude/skills/`.
Abre una sesión de Claude Code con este repositorio y se cargan solas.

## Herramientas extra

| Herramienta | Dónde queda | Para qué |
|---|---|---|
| [frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | `.claude/skills/` | Diseño web menos genérico |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | `.mcp.json` | Que Claude abra y pruebe páginas |
| [MemPalace](https://github.com/MemPalace/mempalace) | `.mcp.json` | Memoria local con búsqueda |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | `.mcp.json` | Comprimir textos largos a pedido |
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | Instalación manual | Usar otros modelos al llegar al límite |

Los MCP se descargan solos con `npx` y `uvx` ([uv](https://docs.astral.sh/uv/)).

- **Playwright en tu PC:** definí `PLAYWRIGHT_MCP_EXECUTABLE_PATH` con la ruta de tu Chrome o Chromium. El valor por defecto es el de las sesiones en la nube.
- **MemPalace:** guarda en `~/.mempalace`. En la nube eso se borra al terminar la sesión; en tu PC queda. `tokenizers<1` está fijado porque la 1.0.0 rompe guardar y buscar.
- **Headroom:** el MCP solo comprime cuando se le pide. Para comprimir todo, en tu PC: `uv tool install --python 3.13 "headroom-ai[all]"` y `headroom wrap claude` (se deshace con `headroom unwrap claude`). La telemetría está apagada en `.mcp.json`; en tu PC apagala con `HEADROOM_BEACON=off`.
- **OmniRoute, en tu PC:** `npm install -g omniroute` (unos 2,5 GB) y `OMNIROUTE_SERVER_HOST=127.0.0.1 omniroute serve`. Sin esa variable escucha en toda la red. Lo que pase por ahí llega a los proveedores que conectes: no lo uses con datos confidenciales.
