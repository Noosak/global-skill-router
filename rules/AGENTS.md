# Domain MCP & Source Index

> Core rules live in `architecture-review/rules/AGENTS.md`.
> Authoritative source index: `global-skill-router/kb_providers.json` and `config/coarse_routes.toml`.

- **Rust / C / C++**: `serena`, `docs_rs`, `compiler_explorer`, `fw_context`
- **Formal**: `z3_smt` (`prove_property` / `prove_batch`)
- **ESP-IDF / FreeRTOS**: `espressif_docs` (fallback: `deepwiki`), `fw_context`, `serena`
- **Zephyr**: `zephyr_docs`, `deepwiki`, `fw_context`
- **Linux**: `manpage`, `linux_diagnostics`, `deepwiki`
- **USB / SWD / JTAG**: `deepwiki` (probe-rs/tinyusb), optional `rea-re`
- **Reverse Engineering**: `rea` (demand-paged `rea-re` plugin)
- **Hardware / PCB**: `z3_smt`, `hardware-pcb-dev/scripts/*`
- **General libs**: `context7`
