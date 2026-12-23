# Domain Routing & MCP Index

> Core: `architecture-review/rules/AGENTS.md`. Index: `kb_providers.json`, `config/coarse_routes.toml`.

- **Route first**: Before non-trivial design, audit, formal, or multi-file work, run `python -B <plugins_root>/scripts/_plugin_verifier.py --route --repo <dir> --query "<topic>"`, read the `1-3` matched `SKILL.md` cards, and prefer listed MCPs over web search or brute-force full-repo reads.
- **Dispatch contract**: Pass matched `SKILL.md` paths and scope/tool guardrails (e.g. read-only, `python -B`) to subagents on disjoint slices; never duplicate full-repo reads across parent and child.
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
