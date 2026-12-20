# Domain MCP Affinity & Cross-Plugin Lifecycle Chains

> Core rigor, boundary abstention, tiered delegation, and `diff_gate_triage.py`
> routing live in `architecture-review` (`rules/AGENTS.md`). When editing
> `~/.gemini/config/plugins`, follow directory-scoped
> `~/.gemini/config/plugins/AGENTS.md`.

## Preferred Domain MCPs

- **Rust / C / C++**: `serena` (LSP), `docs_rs`, `compiler_explorer`, `fw_context`
- **Formal bounds / concurrency**: `z3_smt` (`prove_property` / `prove_batch`)
- **ESP-IDF / FreeRTOS**: `espressif_docs`, `deepwiki`, `fw_context`, `serena`
- **Zephyr / Linux**: `zephyr_docs`, `manpage`, `deepwiki`, `linux_diagnostics`
- **USB / SWD / JTAG / RE**: `rea` (`inspect_pcap_capture`, `decode_signal_recording`)
- **Hardware / PCB**: `gemcad` (`power_and_spice`, `touchstone`, `kicad_pcb_and_drc`), `z3_smt`
- **Self-hosted Gitea / `/swarm`**: `gitea` MCP (local-only when configured)

## Cross-Plugin Lifecycle Chains

- **Protocol / Hot-Path**: `systems-architecture` → `rust-c-cpp-engineering` → `smt-proof-z3` → `blast-radius` → `benchmark-checklist`
- **ESP-IDF / FreeRTOS**: `esp-idf-dev` + `freertos-dev` → `rust-c-cpp-engineering` → `smt-proof-z3` / `protocol-model-checking` → `production-readiness` / `benchmark-checklist`
- **Embedded Driver / Board**: `zephyr-dev` or `linux-dev` → `rust-c-cpp-engineering` → `production-readiness`
- **Hardware / PCB Lifecycle**: `hardware-architecture` → `pcb-cross-verification` → `kicad-audit-gate` → `interrogate`
- **Multi-Branch `/swarm`**: `gitea-swarm-ops` + domain skills → `blast-radius` / `interrogate`
