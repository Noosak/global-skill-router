# Global Skill & MCP Router Plugin

Portable `rules/AGENTS.md` routing index (`<= 1,600` B) mapping engineering domains to installed skills and MCP servers, plus shared `deepwiki` MCP hosting across domains.

- `rules/AGENTS.md`: Preferred domain MCP table and pointer to `kb_providers.json` + `config/coarse_routes.toml`.
- `kb_providers.json`: Declarative registry mapping domains to upstream MCP sources, local compile databases, and raw workspace globs.
- Optional local `mcp_config.json` (gitignored): binds the shared remote `deepwiki` MCP endpoint (`https://mcp.deepwiki.com/mcp`) so Rust, ESP-IDF, Zephyr, Linux, and USB/SWD workflows share one switch.

Core rules live in `Noosak/architecture-review`. Machine-local credentialed integrations stay local-only.

## Verification

```sh
python -B scripts/verify_plugin.py --install-hooks
python -B scripts/verify_plugin.py
```
