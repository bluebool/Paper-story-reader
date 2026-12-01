from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "paper-story-reader"


def fail(message: str) -> None:
    print(f"[FAIL] {message}")
    raise SystemExit(1)


required_files = [
    ROOT / "README.md",
    ROOT / "README.zh-CN.md",
    ROOT / "LICENSE",
    SKILL_DIR / "SKILL.md",
    SKILL_DIR / "agents" / "openai.yaml",
    SKILL_DIR / "references" / "literature-positioning.md",
    SKILL_DIR / "references" / "semantic-annotation.md",
    SKILL_DIR / "references" / "figure-table-analysis.md",
    SKILL_DIR / "references" / "claim-evidence-rubric.md",
    SKILL_DIR / "scripts" / "render_semantic_translation.py",
    ROOT / "examples" / "prompts.md",
    ROOT / "tests" / "quality_cases.json",
]

for path in required_files:
    if not path.is_file():
        fail(f"Missing required file: {path.relative_to(ROOT)}")

skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
if "TODO" in skill:
    fail("SKILL.md still contains TODO markers")

frontmatter = re.match(r"^---\s*\n(.*?)\n---\s*\n", skill, flags=re.DOTALL)
if not frontmatter:
    fail("SKILL.md has no valid YAML frontmatter block")

metadata = frontmatter.group(1)
if not re.search(r"^name:\s*paper-story-reader\s*$", metadata, flags=re.MULTILINE):
    fail("SKILL.md name must be paper-story-reader")
if not re.search(r"^description:\s*\S.+$", metadata, flags=re.MULTILINE):
    fail("SKILL.md needs a non-empty description")

if len(skill.splitlines()) > 500:
    fail("SKILL.md exceeds the 500-line progressive-disclosure guideline")

required_phrases = [
    "Choose the reading mode first",
    "略读 / Skim",
    "精读 / Deep",
    "Phase 1",
    "Do not proceed until the user confirms",
    "Phase 2",
    "Phase 3",
    "Phase 4",
    "Phase 5",
    "literature-positioning.md",
    "semantic-annotation.md",
    "render_semantic_translation.py",
    "Do not paste the complete translation into chat",
    "Do not launch a browser, capture a screenshot",
    "figure-table-analysis.md",
    "claim-evidence-rubric.md",
    "paper-state.json",
    "source fingerprint",
    "two-stage search",
    "Do not create a contact sheet",
]
for phrase in required_phrases:
    if phrase not in skill:
        fail(f"SKILL.md is missing required workflow text: {phrase}")

literature = (SKILL_DIR / "references" / "literature-positioning.md").read_text(encoding="utf-8")
for phrase in ["Stage 1: candidate discovery", "Stage 2: primary-source verification", "short result summaries"]:
    if phrase not in literature:
        fail(f"literature-positioning.md is missing token-efficient search guidance: {phrase}")

figures = (SKILL_DIR / "references" / "figure-table-analysis.md").read_text(encoding="utf-8")
for phrase in ["Single-pass visual inspection", "Do not create a contact sheet", "crop the exact figure"]:
    if phrase not in figures:
        fail(f"figure-table-analysis.md is missing single-pass inspection guidance: {phrase}")

agent_config = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
if "$paper-story-reader" not in agent_config:
    fail("agents/openai.yaml default_prompt must mention $paper-story-reader")

with (ROOT / "tests" / "quality_cases.json").open(encoding="utf-8") as handle:
    cases = json.load(handle)
if cases.get("skill") != "paper-story-reader" or len(cases.get("cases", [])) < 5:
    fail("quality_cases.json must contain at least five cases for paper-story-reader")

print("[OK] Repository structure and required workflow checks passed.")
print(f"[OK] Skill lines: {len(skill.splitlines())}")
print(f"[OK] Behavioral cases: {len(cases['cases'])}")
sys.exit(0)
