---
trigger: always_on
---

# Local Domain & MCP Auto-Routing Extension

> Core rigor, review gates, and formal routing live in `architecture-review`
> (`rules/AGENTS.md`). This rule extends domain/MCP routing and GitHub sync
> discipline for installed plugins. Workspace `AGENTS.md`/`GEMINI.md` overrides
> conflicting clauses only.

## GitHub-Synced Plugin Repositories

Nine portable plugin repositories live in place and sync with GitHub (`Noosak/*`):
- `formal-verification` ↔ `Noosak/formal-verification`
- `architecture-review` ↔ `Noosak/architecture-review`
- `hardware-pcb-dev` ↔ `Noosak/hardware-pcb-dev`
- `systems-lang-dev` ↔ `Noosak/systems-lang-dev`
- `esp-idf-freertos-dev` ↔ `Noosak/esp-idf-freertos-dev`
- `zephyr-linux-dev` ↔ `Noosak/zephyr-linux-dev`
- `embedded-debug-re` ↔ `Noosak/embedded-debug-re`
- `pstack-essentials` ↔ `Noosak/pstack-essentials`
- `global-skill-router` ↔ `Noosak/global-skill-router`

Update discipline:
1. **Edit in place**: Never use shadow copies or NTFS junctions.
2. **Fetch first**: Before editing (or on status checks), run
   `git fetch origin && git status -sb` and report local/ahead/behind state.
3. **Script-first & budgets**: Encode mechanical checks in scripts + tests;
   keep `rules/AGENTS.md < 5.8 KB` & `< 400` chars/line, `.md < 600` chars/line,
   `.py < 800` lines, and strict LF (`\n`, zero `\r`).
4. **Gate & push**: Confirm `core.hooksPath=.githooks`, run
   `python -B <repo>/scripts/verify_plugin.py` (`0` failures, `0` skipped,
   `preflight_sanitize.py --check-skill-decoupling` = `0 findings`), commit as
   `Noosak` noreply without skipping hooks, and immediately `git push origin main`.
5. **Local-only separation**: Keep `mcp_config.json`, `venvs/`, `.venv/`, tokens,
   local paths, and OS-wrapper pins gitignored; machine-local plugins (e.g.,
   `gitea-ops`) stay local-only and are never pushed to GitHub.

## Local Domain & MCP Routing Table

| Task / Trigger | Auto-Load Skill(s) | Preferred MCP / Tool |
| :--- | :--- | :--- |
| Rust / C / C++ or FFI engineering | `rust-c-cpp-engineering` | `serena`, `docs_rs`, `compiler_explorer`, `fw_context` |
| SIL / DST / Fuzzing / QEMU / E2E / HIL benches | `simulation-testing` | Host SIL, `qemu-system-*`, sanitizers, `cargo-miri` |
| Zephyr RTOS (`west`, DTS, `.overlay`, Kconfig) | `zephyr-dev` | `zephyr_docs`, `deepwiki`, `fw_context` |
| ESP-IDF (ESP32/S3/C3, IRAM/DMA, USB, Wi-Fi) | `esp-idf-dev` | `espressif_docs`, `deepwiki`, `fw_context`, `serena` |
| FreeRTOS (tasks, ISRs, queues, SMP, WDT) | `freertos-dev` | `deepwiki`, `fw_context`, `protocol-model-checking` |
| Linux kernel / OpenWrt / Buildroot / Yocto | `linux-dev` | `manpage`, `deepwiki`, `linux_diagnostics` |
| USB 2.0 / WinUSB / SWD / JTAG / CMSIS-DAP / OpenOCD | `embedded-usb-debug` | `rea` (`inspect_pcap_capture`, `decode_signal_recording`) |
| Reverse engineering binaries / firmware / captures | `reverse-engineer-anything` | `rea` MCP (skip on ordinary source repos) |
| Gitea Issues / PRs / branches / `/swarm` releases | `gitea-swarm-ops` | `gitea` MCP (when configured locally) |
| Bug fix with cheap local regression test target | `tdd` | Write failing test first, fix minimally, re-run |
| Hardware / PCB pre-design, SSOT, derating | `hardware-architecture` | `extract_datasheet.py`, `ssot_z3_check.py`, `z3_smt` |
| Pre-schematic SI / power / control cross-check | `pcb-cross-verification` + `gemcad-spice-power` | `z3_smt`, `MATLAB`, `ngspice`, `gemcad` tools |
| KiCad schematic/PCB ERC/DRC & tapeout audit | `kicad-audit-gate` | `kicad_pcb_and_drc`, `gemcad_viewer_open`, `kicad_audit.py` |
| Polish README / RFC / PR prose (remove AI tone) | `unslop` | Direct, concrete prose |

## Local Multi-Skill Chains

- **Protocol / Hot-Path**: `systems-architecture` → `rust-c-cpp-engineering` → `smt-proof-z3` → `blast-radius` → `benchmark-checklist`.
- **ESP-IDF / FreeRTOS**: `esp-idf-dev` + `freertos-dev` → `rust-c-cpp-engineering` → `smt-proof-z3` / `protocol-model-checking` → `production-readiness` / `benchmark-checklist`.
- **Embedded Driver / Board**: `zephyr-dev` or `linux-dev` → `rust-c-cpp-engineering` → `production-readiness`.
- **Hardware / PCB Lifecycle**: `hardware-architecture` → `pcb-cross-verification` → `kicad-audit-gate` → `interrogate`.
- **Multi-Branch `/swarm`**: `gitea-swarm-ops` + domain skills → `blast-radius` / `interrogate`.
