#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check ADK pattern conformance for a skill")
    parser.add_argument("--skill-path", required=True, help="Path to target skill directory")
    return parser.parse_args()


def fail(msg: str) -> int:
    print(f"FAIL: {msg}")
    return 1


def main() -> int:
    args = parse_args()
    skill_path = Path(args.skill_path).expanduser().resolve()
    skill_md = skill_path / "SKILL.md"

    if not skill_md.exists():
        return fail("SKILL.md not found")

    text = skill_md.read_text(encoding="utf-8", errors="ignore")

    required_sections = ["## Pattern", "## Input Contract", "## Output Contract"]
    missing_sections = [section for section in required_sections if section not in text]
    if missing_sections:
        return fail(f"missing required sections: {', '.join(missing_sections)}")

    tag_line = None
    for line in text.splitlines():
        if "ADK 5-pattern tags:" in line:
            tag_line = line
            break

    if not tag_line:
        return fail("missing 'ADK 5-pattern tags' line in Pattern section")

    tags = set(re.findall(r"`([^`]+)`", tag_line))
    valid_tags = {"Tool Wrapper", "Generator", "Reviewer", "Inversion", "Pipeline"}
    bad_tags = tags - valid_tags
    if bad_tags:
        return fail(f"unknown pattern tags: {', '.join(sorted(bad_tags))}")

    problems: list[str] = []

    if "Tool Wrapper" in tags:
        ref_dir = skill_path / "references"
        has_references = ref_dir.exists() and any(ref_dir.glob("*.md"))
        has_script_wrapping = "scripts/" in text
        if not has_references and not has_script_wrapping:
            problems.append("Tool Wrapper requires references/*.md or explicit script-wrapping workflow")

    if "Generator" in tags:
        assets_dir = skill_path / "assets"
        has_assets = assets_dir.exists() and any(assets_dir.iterdir())
        has_template_reference = "template" in text.lower()
        if not has_assets and not has_template_reference:
            problems.append("Generator requires assets/ templates or explicit template reference")

    if "Reviewer" in tags:
        reviewer_keywords = ["checklist", "severity", "validate", "check"]
        if not any(keyword in text.lower() for keyword in reviewer_keywords):
            problems.append("Reviewer should mention checklist, severity, or explicit validation rules")

    if "Inversion" in tags:
        inversion_keywords = ["discovery", "question", "clarify", "constraint", "unclear", "ask"]
        if not any(keyword in text.lower() for keyword in inversion_keywords):
            problems.append("Inversion should include discovery/questions or constraint-clarification flow")

    if "Pipeline" in tags:
        pipeline_keywords = ["gate", "step 1", "workflow", "phase"]
        if not any(keyword in text.lower() for keyword in pipeline_keywords):
            problems.append("Pipeline should include explicit steps and preferably gate conditions")

    if problems:
        print("FAIL: pattern conformance issues found:")
        for p in problems:
            print(f"- {p}")
        return 1

    print("PASS: skill conforms to selected ADK 5-pattern structure")
    print(f"patterns: {', '.join(sorted(tags))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
