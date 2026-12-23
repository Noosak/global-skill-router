#!/usr/bin/env python3
"""Unit tests for global-skill-router kb_providers.json and rules budgets."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KB_JSON = REPO_ROOT / "kb_providers.json"
AGENTS_MD = REPO_ROOT / "rules" / "AGENTS.md"
VALID_KINDS = {"mcp_repo", "mcp_tool", "local_compile_db", "local_script", "workspace_glob"}


class KbProvidersTest(unittest.TestCase):
    def test_kb_providers_schema_and_unique_ids(self) -> None:
        raw = KB_JSON.read_bytes()
        self.assertNotIn(b"\r", raw)
        data = json.loads(raw.decode("utf-8"))
        self.assertEqual(data.get("schema_version"), 1)
        self.assertEqual(data.get("registry"), "global-skill-router")
        providers = data.get("providers")
        self.assertIsInstance(providers, list)
        self.assertGreaterEqual(len(providers), 6)

        seen: set[str] = set()
        for entry in providers:
            pid = entry["id"]
            self.assertNotIn(pid, seen, f"duplicate id: {pid}")
            seen.add(pid)
            self.assertTrue(entry["title"].strip())
            self.assertEqual(entry["unanchored_stop"], "[BLOCKED_SPEC_UNANCHORED]")
            self.assertTrue(entry["sources"])
            for src in entry["sources"]:
                self.assertIn(src["kind"], VALID_KINDS)

    def test_agents_md_budget_and_lf(self) -> None:
        raw = AGENTS_MD.read_bytes()
        self.assertNotIn(b"\r", raw)
        self.assertLessEqual(len(raw), 1600, f"rules/AGENTS.md too large: {len(raw)} B")
        text = raw.decode("utf-8")
        self.assertIn("--route", text)
        self.assertIn("SKILL.md", text)
        self.assertIn("customization://", text)
        max_line = max((len(line) for line in text.splitlines()), default=0)
        self.assertLess(max_line, 400, f"line too long: {max_line} chars")


if __name__ == "__main__":
    unittest.main()
