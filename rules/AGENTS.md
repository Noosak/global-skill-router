# Domain MCP & Source Index

> Core rules live in `architecture-review/rules/AGENTS.md`.
> Authoritative source index: `global-skill-router/kb_providers.json` and `config/coarse_routes.toml`.

- **Rust / C / C++**: `serena`, `docs_rs`, `compiler_explorer`, `fw_context`
- **Formal**: `z3_smt` (`prove_property` / `prove_batch`)
- **ESP-IDF / FreeRTOS**: `espressif_docs` (fallback: `deepwiki`), `fw_context`, `serena`
- **Zephyr / Linux**: `zephyr_docs`, `manpage`, `deepwiki`, `linux_diagnostics`
- **USB / SWD / JTAG / RE**: `rea`
- **Hardware / PCB**: `z3_smt`, `hardware-pcb-dev/scripts/*`
- **General libs**: `context7`
