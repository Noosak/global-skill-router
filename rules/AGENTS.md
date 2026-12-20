# Domain MCP Affinity & Cross-Plugin Lifecycle Chains

> Core rigor, boundary abstention, tiered delegation, and `diff_gate_triage.py`
> routing live in `architecture-review` (`rules/AGENTS.md`). Editing
> `~/.gemini/config/plugins` follows its local `AGENTS.md`.

## Preferred Domain MCPs

- **Rust/C/C++**: `serena`, `docs_rs` (crates), `compiler_explorer`, `fw_context`
- **Formal**: `z3_smt` (`prove_property` / `prove_batch`)
- **ESP-IDF/FreeRTOS**: `espressif_docs` (fallback: `deepwiki` `espressif/esp-idf`), `fw_context`, `serena`
- **Zephyr/Linux**: `zephyr_docs`, `manpage`, `deepwiki`, `linux_diagnostics`
- **USB/SWD/JTAG/RE**: `rea` (`inspect_pcap_capture`, `decode_signal_recording`)
- **Hardware/PCB**: `z3_smt`, `hardware-pcb-dev/scripts/*` (`gemcad` when `cad` enabled)
- **Web/app docs**: `context7` (general libs only; prefer domain MCPs above)
- **KB mount**: `kb_providers.json` resolved 0-hop via `diff_gate_triage.py --repo|--query`
- **Gitea/`/swarm`**: `gitea` MCP (local-only when configured)

## Cross-Plugin Lifecycle Chains

- **Protocol / Hot-Path**: `systems-architecture` → `rust-c-cpp-engineering` → `smt-proof-z3` → `blast-radius` → `benchmark-checklist`
- **ESP-IDF / FreeRTOS**: `esp-idf-dev` + `freertos-dev` → `rust-c-cpp-engineering` → `smt-proof-z3` / `protocol-model-checking` → `production-readiness` / `benchmark-checklist`
- **Embedded Driver / Board**: `zephyr-dev` or `linux-dev` → `rust-c-cpp-engineering` → `production-readiness`
- **Hardware / PCB**: `hardware-architecture` → `pcb-cross-verification` → `kicad-audit-gate` → `interrogate`
- **Multi-Branch `/swarm`**: `gitea-swarm-ops` + domain skills → `blast-radius` / `interrogate`
