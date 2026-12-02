"""Hostile MRB #303: digest FR #300 MCP-only open, one card, typed brief (PR #303)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VISIONARY = ROOT / ".grok" / "skills" / "visionary" / "SKILL.md"
CATALOG = ROOT / "apps" / "mcp-catalog" / "catalog" / "visionary" / "SKILL.md"
PROGRAM = ROOT / "launcher" / "Program.cs"
LAUNCHER_README = ROOT / "launcher" / "README.md"


def test_mrb303_fr300_visionary_catalog_mirror():
    assert VISIONARY.is_file() and CATALOG.is_file()
    assert VISIONARY.read_bytes() == CATALOG.read_bytes()


def test_mrb303_fr300_opening_intake_mcp_one_card():
    text = VISIONARY.read_text(encoding="utf-8")
    section_start = text.index("### CAST IRON — opening intake")
    section_end = text.index("### Gates before park", section_start)
    opening = text[section_start:section_end]
    for needle in (
        "plan.ntsa.uk/mcp",
        "one card",
        "Do not fall back to the clone",
        "FR digest",
        "No further multiple-choice cards until that brief",
    ):
        assert needle in opening, f"visionary opening missing {needle}"
    assert "What are we building?" not in opening
    assert "Project shape" not in opening
    assert "in this order" not in opening


def test_mrb303_fr301_opening_brief_matches_skill_rule():
    prog = PROGRAM.read_text(encoding="utf-8")
    for needle in (
        "OpeningBrief",
        "plan.ntsa.uk/mcp",
        "get_skill visionary",
        "Do not read a local git clone",
        "ONE multiple-choice card",
        "FR digest",
        "No further cards until that brief is in",
    ):
        assert needle in prog, f"Program.cs missing {needle}"


def test_mrb303_launcher_readme_documents_mcp_opening():
    """launcher/README must not describe the pre-#300 three-card opening."""
    readme = LAUNCHER_README.read_text(encoding="utf-8")
    assert "plan.ntsa.uk/mcp" in readme
    assert "then project shape" not in readme
    assert "one start card" in readme.lower()