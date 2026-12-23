# Domain MCP & Plugin Index

> Core: `architecture-review/rules/AGENTS.md`. Index: `kb_providers.json`, `config/coarse_routes.toml`.
> If a needed plugin below is disabled, output `[<dir>](customization://<dir>)` first so the user can live-enable it (no restart).

- **Rust / C / C++** (`systems-lang-dev`): `serena`, `docs_rs`, `compiler_explorer`, `fw_context`
- **Formal** (`formal-verification`): `z3_smt`
- **ESP-IDF / FreeRTOS** (`esp-idf-freertos-dev`): `espressif_docs` (fallback `deepwiki`), `fw_context`
- **Zephyr** (`zephyr-dev`): `zephyr_docs`, `deepwiki`, `fw_context`
- **Linux** (`linux-dev`): `manpage`, `linux_diagnostics`, `deepwiki`
- **USB / SWD / JTAG** (`embedded-usb-debug`): `deepwiki` (probe-rs/tinyusb)
- **Reverse Eng** (`rea-re`): `rea`
- **Hardware / PCB** (`hardware-pcb-dev`): `z3_smt`, `scripts/*`
- **General libs** (`context7`): `context7`
