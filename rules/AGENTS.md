---
trigger: always_on
---

# Local Domain & MCP Auto-Routing Extension

> Core rigor, review gates, and formal routing live in `architecture-review`
> (`rules/AGENTS.md`). This rule extends domain/MCP routing, superproject sync
> discipline, and parallel conflict isolation. Workspace `AGENTS.md`/`GEMINI.md`
> overrides conflicting clauses only.

## GitHub-Synced Superproject & 9 Submodules

`~/.gemini/config/plugins` is the `Noosak/antigravity-plugins` superproject
tracking 9 portable `Noosak/*` Git submodules (`../<name>.git`, `branch = main`):
- `formal-verification`, `architecture-review`, `hardware-pcb-dev`
- `systems-lang-dev`, `esp-idf-freertos-dev`, `zephyr-linux-dev`
- `embedded-debug-re`, `pstack-essentials`, `global-skill-router`

Two-step update discipline:
1. **Edit in place**: Never use shadow copies or junctions.
2. **Fetch first**: Run `git fetch origin && git status -sb` before editing or
   on status checks; report local, ahead, or behind state upfront.
3. **Child first, then superproject**: Verify (`scripts/verify_plugin.py`),
   commit as `Noosak` noreply (never skip hooks), and `git push origin main`
   inside each modified submodule **before** running
   `python -B scripts/manage_submodules.py verify` and pushing updated gitlink(s)
   from the superproject. Never record an unpushed child SHA in the superproject.
4. **Budgets & local-only separation**: Keep `rules/AGENTS.md < 5.8 KB` & `< 400`
   chars/line, `.md < 600` chars/line, `.py < 800` lines, and strict LF. Keep
   `mcp_config.json`, `venvs/`, `.venv/`, tokens, and local-only plugins
   (e.g., `gitea-ops`) gitignored and never pushed to GitHub.

## Tiered Delegation & Parallel Conflict Isolation

- **Executor briefs (`Helium`/worker)**: Freeze symmetric lifecycles
  (`acquire/connect <-> release/isolate/finally`), bound scope to `1-3` files,
  and list exact 1-command verification gates.
- **Reviewers (`Neon`/`interrogate`)**: Operate strictly read-only on target
  repos (`0` git mutations or in-tree temp writes), run `diff_gate_triage.py`,
  and emit **`[ESCALATE_TO_PLANNER]`** on: `(a)` `0->1` ADR/capacity redesign,
  `(b)` first-time/vacuous TLA+/Z3 spec work, `(c)` multi-physics/SI fault
  bisection lacking hardware proof, or `(d)` `>=2` non-converging rework rounds.
- **Parallel tests & workers**: Use `Workspace: "share"|"branch"` for concurrent
  writers; bind ephemeral ports (`127.0.0.1:0`) and `TempDir`/PID-scoped IPC
  in automated tests; guard physical HIL hardware with an exclusive OS file lock.
- **Boundary abstention**: Respect each skill's `Boundary & Stop Conditions`;
  emit `[OUT_OF_BOUNDARY]`, `[BLOCKED_SPEC_UNANCHORED]`, or
  `[BLOCKED_MISSING_PREREQ]` instead of guessing unanchored specs or faking
  missing tools/hardware.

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
