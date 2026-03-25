#!/usr/bin/env python3
"""
Scan ArkTS (.ets) files for common guardrail violations.

Usage:
  python3 scripts/arkts_guardrail_check.py --root .
  python3 scripts/arkts_guardrail_check.py --root . --json
  python3 scripts/arkts_guardrail_check.py --root . --fail-on-error
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


EXCLUDED_DIRS = {
    ".git",
    "node_modules",
    "oh_modules",
    "build",
    "dist",
    ".orchestrator",
}


@dataclass
class Finding:
    path: str
    line: int
    rule: str
    level: str
    message: str


ERROR_PATTERNS = [
    (re.compile(r":\s*any\b"), "arkts-no-any-unknown", "error", "Avoid `any`; use explicit concrete types."),
    (re.compile(r":\s*unknown\b"), "arkts-no-any-unknown", "error", "Avoid `unknown`; use explicit concrete types."),
    (re.compile(r"\bas\s+any\b"), "arkts-no-any-unknown", "error", "Avoid `as any`; use explicit typing."),
    (re.compile(r"\b@ts-ignore\b"), "arkts-no-ts-ignore", "error", "Do not use `@ts-ignore` in ArkTS."),
    (re.compile(r"\b@ts-nocheck\b"), "arkts-no-ts-ignore", "error", "Do not use `@ts-nocheck` in ArkTS."),
]

WARNING_PATTERNS = [
    (
        re.compile(r"@\s*(State|Prop|Link|Provide|Consume|ObjectLink|Observed)\b"),
        "arkui-v1-decorator",
        "warning",
        "V1 state decorator detected; use V2 decorators unless explicitly required.",
    ),
]

BUILD_START = re.compile(r"^\s*build\s*\(\s*\)\s*\{")
BUILDER_ANNOTATION = re.compile(r"^\s*@Builder\b")
LOCAL_DECL = re.compile(r"\b(let|const|var)\s+[A-Za-z_]\w*")


def should_skip(path: Path) -> bool:
    return any(part in EXCLUDED_DIRS for part in path.parts)


def discover_ets(root: Path) -> List[Path]:
    return sorted([p for p in root.rglob("*.ets") if p.is_file() and not should_skip(p)])


def scan_file(path: Path, root: Path) -> List[Finding]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    findings: List[Finding] = []

    for idx, line in enumerate(lines, start=1):
        for pattern, rule, level, message in ERROR_PATTERNS:
            if pattern.search(line):
                findings.append(Finding(str(path.relative_to(root)), idx, rule, level, message))
        for pattern, rule, level, message in WARNING_PATTERNS:
            if pattern.search(line):
                findings.append(Finding(str(path.relative_to(root)), idx, rule, level, message))

    # Heuristic: local declaration inside build()/@Builder methods.
    in_builder = False
    brace_depth = 0
    pending_builder_func = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if BUILDER_ANNOTATION.search(stripped):
            pending_builder_func = True
            continue

        if BUILD_START.search(line):
            in_builder = True
            brace_depth = 1
        elif pending_builder_func and re.search(r"^\s*[A-Za-z_]\w*\s*\([^)]*\)\s*\{", line):
            in_builder = True
            brace_depth = 1
            pending_builder_func = False

        if in_builder and LOCAL_DECL.search(line):
            findings.append(
                Finding(
                    str(path.relative_to(root)),
                    idx,
                    "arkui-build-purity",
                    "warning",
                    "Local declaration detected inside build/@Builder; move computation outside UI block.",
                )
            )

        if in_builder:
            opens = line.count("{")
            closes = line.count("}")
            if idx > 1:
                brace_depth += opens - closes
            if brace_depth <= 0:
                in_builder = False
                brace_depth = 0

    return findings


def summarize(findings: List[Finding]) -> Dict[str, int]:
    summary = {"error": 0, "warning": 0}
    for f in findings:
        summary[f.level] = summary.get(f.level, 0) + 1
    return summary


def render_text(findings: List[Finding]) -> str:
    if not findings:
        return "No guardrail findings."
    lines: List[str] = []
    for f in findings:
        lines.append(f"[{f.level.upper()}] {f.path}:{f.line} {f.rule} - {f.message}")
    s = summarize(findings)
    lines.append(f"summary: error={s.get('error', 0)} warning={s.get('warning', 0)}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="ArkTS guardrail checker for .ets files.")
    parser.add_argument("--root", default=".", help="Project root path.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    parser.add_argument(
        "--max-findings",
        type=int,
        default=200,
        help="Max findings to print (0 means no limit).",
    )
    parser.add_argument("--fail-on-error", action="store_true", help="Exit with code 2 when error findings exist.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    files = discover_ets(root)
    findings: List[Finding] = []
    for path in files:
        findings.extend(scan_file(path, root))

    s = summarize(findings)
    payload = {
        "root": str(root),
        "file_count": len(files),
        "summary": s,
        "findings": [
            {
                "path": f.path,
                "line": f.line,
                "rule": f.rule,
                "level": f.level,
                "message": f.message,
            }
            for f in findings
        ],
    }

    max_findings = args.max_findings if args.max_findings >= 0 else 200
    if max_findings > 0 and len(findings) > max_findings:
        visible = findings[:max_findings]
        truncated = True
    else:
        visible = findings
        truncated = False

    if args.json:
        payload["truncated"] = truncated
        payload["max_findings"] = max_findings
        payload["visible_findings"] = [
            {
                "path": f.path,
                "line": f.line,
                "rule": f.rule,
                "level": f.level,
                "message": f.message,
            }
            for f in visible
        ]
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        text = render_text(visible)
        if truncated:
            text += f"\n... truncated: showing {len(visible)} / {len(findings)} findings"
        print(text)

    if args.fail_on_error and s.get("error", 0) > 0:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
