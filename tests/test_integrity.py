"""Integrity tests across manifest, packaging, skills, agents, and documentation."""

from __future__ import annotations

import asyncio
import json
import sys
import tomllib
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parent.parent
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

import server.main as main  # noqa: E402


def test_manifest_pyproject_security_versions_match() -> None:
    manifest = json.loads((SRC_ROOT / "manifest.json").read_text(encoding="utf-8"))
    pyproject = tomllib.loads((SRC_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    security_md = (SRC_ROOT / "SECURITY.md").read_text(encoding="utf-8")

    version = manifest["version"]
    assert pyproject["project"]["version"] == version
    assert f"| {version}" in security_md
    assert "✅ Yes (current)" in security_md


def test_pyproject_dependencies_include_python_docx_and_pin_mcp() -> None:
    pyproject = tomllib.loads((SRC_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    deps = pyproject["project"]["dependencies"]
    assert any(d.startswith("mcp[cli]") and "<2" in d for d in deps)
    assert any(d.startswith("python-docx") for d in deps)


def test_manifest_tools_skills_and_agents_exist() -> None:
    manifest = json.loads((SRC_ROOT / "manifest.json").read_text(encoding="utf-8"))
    registered_tools = {t.name for t in asyncio.run(main.mcp.list_tools())}
    manifest_tools = {t["name"] for t in manifest["tools"]}
    assert manifest_tools == registered_tools

    for case_type in main.CASE_TYPES:
        skill_path = SRC_ROOT / "skills" / f"{case_type}-draft" / "SKILL.md"
        assert skill_path.is_file(), f"Missing skill file: {skill_path}"

    for agent in main.AGENT_NAMES:
        agent_path = SRC_ROOT / "agents" / agent / f"{agent}.md"
        assert agent_path.is_file(), f"Missing agent file: {agent_path}"
        text = agent_path.read_text(encoding="utf-8")
        assert "${CLAUDE_PLUGIN_ROOT}" not in text
        assert "pair_md_to_docx.sh" not in text


def test_gitignore_excludes_case_facts_and_case_config() -> None:
    gitignore = (SRC_ROOT / ".gitignore").read_text(encoding="utf-8")
    lines = {line.strip() for line in gitignore.splitlines()}
    assert "case-facts.md" in lines
    assert "case-config.md" in lines


def test_no_false_privacy_promises() -> None:
    for rel in ("README.md", "PRIVACY.md", "manifest.json", "server/main.py"):
        text = (SRC_ROOT / rel).read_text(encoding="utf-8").lower()
        assert "zero data leaves" not in text, rel
        assert "llm-blind" not in text, rel
        assert "never leaves your machine" not in text, rel


def test_docs_and_legal_consistency() -> None:
    readme = (SRC_ROOT / "README.md").read_text(encoding="utf-8")
    assert "Section 13 patent-revocation" not in readme
    assert "Section 64 patent-revocation" in readme
    assert "final-draft.md" in readme

    sample_readme = (SRC_ROOT / "SAMPLE-CASES" / "README.md").read_text(encoding="utf-8")
    assert "→ draft →" not in sample_readme
    assert "get_agent_instructions()" in sample_readme

    for rel in (
        "skills/_drafting_common/SKILL.md",
        "skills/_ip_drafting_base/SKILL.md",
        "skills/trademark-infringement-suit-draft/SKILL.md",
        "skills/passing-off-suit-draft/SKILL.md",
        "agents/verifier/verifier.md",
    ):
        text = (SRC_ROOT / rel).read_text(encoding="utf-8")
        assert "Article 75" not in text, rel

    for rel in (
        "agents/overseer/overseer.md",
        "agents/verifier/verifier.md",
        "skills/interim-injunction-application-ip-draft/SKILL.md",
    ):
        text = (SRC_ROOT / rel).read_text(encoding="utf-8")
        assert "six-month" not in text.lower(), rel

    overseer = (SRC_ROOT / "agents" / "overseer" / "overseer.md").read_text(encoding="utf-8")
    assert "52(1)(za)" not in overseer
    assert "52(1)(b)" in overseer
