# Domain Routing & MCP Index

> Core: `architecture-review/rules/AGENTS.md`. Index: `kb_providers.json`, `config/coarse_routes.toml`.

- **Route first**: Before reading source files on non-trivial work, `read_file` 1-3 matching `SKILL.md` paths directly from `<skills>` (or run `scripts/_plugin_verifier.py --route --repo <dir> --query "<topic>"`), prefer listed MCPs over web search, and begin your final reply with `Skills: [...]`.
- **Dispatch contract**: Keep design, synthesis, and final verification on the main thread; delegate bounded disjoint slices to lighter-tier subagents (`flash` for narrow/high-volume slices, `inherit` for deep reasoning) with matched `SKILL.md` paths and guardrails (read-only, `python -B`), never duplicating full-repo reads across parent and child.
- **Demand-paged plugins**: If a needed plugin is disabled, output `[<dir>](customization://<dir>)` first to live-enable it.

- **Rust / C / C++** (`systems-lang-dev`): `serena`, `docs_rs`, `compiler_explorer`, `fw_context`
- **Formal** (`formal-verification`): `z3_smt`
- **ESP-IDF / FreeRTOS** (`esp-idf-freertos-dev`): `espressif_docs` (fallback `deepwiki`), `fw_context`
- **Zephyr** (`zephyr-dev`): `zephyr_docs`, `deepwiki`, `fw_context`
- **Linux** (`linux-dev`): `manpage`, `linux_diagnostics`, `deepwiki`
- **USB / SWD / JTAG** (`embedded-usb-debug`): `deepwiki` (probe-rs/tinyusb)
- **Reverse Eng** (`rea-re`): `rea`
- **Hardware / PCB** (`hardware-pcb-dev`): `z3_smt`, `scripts/*`
- **General libs** (`context7`): `context7`
