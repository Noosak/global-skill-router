# Global Skill & MCP Auto-Router Plugin

Portable always-on `rules/AGENTS.md` routing extension that maps engineering tasks to the matching installed skill and MCP tool while documenting GitHub-synced plugin repository hygiene.

## Bundled Components

- `rules/AGENTS.md`: Compact (`< 2,000` B, `< 400` chars/line) routing table covering systems languages, SIL/DST/HIL testing, RTOS/Linux, USB/SWD/JTAG debug, reverse engineering, TDD/unslop, and hardware/PCB workflows, plus multi-skill lifecycle chains.
- `kb_providers.json`: Centralized declarative registry mapping engineering domains to existing upstream MCP sources, local compile databases, bundled scripts, and raw workspace globs (consumed zero-hop by `diff_gate_triage.py --repo` / `--query`; projects may add optional repo-local `.kb_mounts.json`).

Core engineering rigor and formal review routing live in `Noosak/architecture-review`. Machine-local credentialed integrations (such as self-hosted Gitea) remain local-only.

## Verification

```sh
python -B scripts/verify_plugin.py --install-hooks
python -B scripts/verify_plugin.py
```
