# Domain Routing & MCP Index

> Core: `architecture-review/rules/AGENTS.md`. Index: `kb_providers.json`, `config/coarse_routes.toml`.

- **Route first**: Prefer listed MCPs below over web search (optional keyword route: `scripts/_plugin_verifier.py --route --repo <dir> --query "<topic>"`).
- **Dispatch contract**: Keep design, synthesis, and final verification on main; delegate disjoint slices (`flash` narrow, `inherit` deep) with `SKILL.md` paths + guardrails (read-only, `python -B`), zero duplicate full-repo reads.
- **Local offload**: Read <=200 KB repo docs directly; on 100+ raw docs / >=500 KB sparse logs/BOMs, prefer embedding shortlist -> read_file or on-demand 9B (scripts/local_map_reduce.py, fail-fast, no downgrade).
- **Demand-paged plugins**: If a needed plugin is disabled, output `[<dir>](customization://<dir>)` first to live-enable it.

- **Rust / C / C++** (`systems-lang-dev`): `serena`, `docs_rs`, `compiler_explorer`, `fw_context`
- **Formal** (`formal-verification`): `z3_smt`
- **ESP-IDF / FreeRTOS** (`esp-idf-freertos-dev`): `espressif_docs` (fallback `deepwiki`), `fw_context`
- **Zephyr** (`zephyr-dev`): `zephyr_docs`, `deepwiki`, `fw_context`
- **Linux** (`linux-dev`): `manpage`, `linux_diagnostics`, `deepwiki`
- **Protocols (USB / ADI / RVDM / SDI)** (`protocol-engineering`): `deepwiki` (probe-rs/tinyusb/CherryUSB)
- **Embedded Core (DMA / Clocking)** (`embedded-core`): `deepwiki`
- **Reverse Eng** (`rea-re`): `rea`
- **Hardware / PCB** (`hardware-pcb-dev`): `z3_smt`, `scripts/*`
- **General libs** (`context7`): `context7`
