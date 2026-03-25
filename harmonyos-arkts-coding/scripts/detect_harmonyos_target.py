#!/usr/bin/env python3
"""
Detect HarmonyOS app model and infer target API from local project config files.

Usage:
  python3 scripts/detect_harmonyos_target.py --root .
  python3 scripts/detect_harmonyos_target.py --root . --json
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional


EXCLUDED_DIRS = {
    ".git",
    "node_modules",
    "oh_modules",
    "build",
    "dist",
    ".orchestrator",
}

TARGET_FILES = {
    "build-profile.json5",
    "module.json5",
    "app.json5",
    "config.json",
    "hvigorfile.ts",
    "hvigorfile.js",
    "hvigor-config.json5",
}

API_PATTERNS = {
    "targetAPIVersion": re.compile(r'"targetAPIVersion"\s*:\s*([^,\n]+)'),
    "targetApiVersion": re.compile(r'"targetApiVersion"\s*:\s*([^,\n]+)'),
    "targetSdkVersion": re.compile(r'"targetSdkVersion"\s*:\s*([^,\n]+)'),
    "compatibleSdkVersion": re.compile(r'"compatibleSdkVersion"\s*:\s*([^,\n]+)'),
    "compileSdkVersion": re.compile(r'"compileSdkVersion"\s*:\s*([^,\n]+)'),
    "minAPIVersion": re.compile(r'"minAPIVersion"\s*:\s*([^,\n]+)'),
    "minApiVersion": re.compile(r'"minApiVersion"\s*:\s*([^,\n]+)'),
}

PRIORITY = [
    "targetAPIVersion",
    "targetApiVersion",
    "targetSdkVersion",
    "compatibleSdkVersion",
    "compileSdkVersion",
    "minAPIVersion",
    "minApiVersion",
]


@dataclass
class FileResult:
    path: str
    model_hint: Optional[str]
    api_values: Dict[str, int]


def should_skip(path: Path) -> bool:
    return any(part in EXCLUDED_DIRS for part in path.parts)


def discover_files(root: Path) -> List[Path]:
    files: List[Path] = []
    for p in root.rglob("*"):
        if should_skip(p):
            continue
        if p.is_file() and p.name in TARGET_FILES:
            files.append(p)
    return sorted(files)


def infer_model_hint(path: Path, content: str) -> Optional[str]:
    if path.name == "module.json5":
        return "stage"
    if path.name == "config.json":
        return "fa"
    if "Stage模型" in content or "stage" in content.lower():
        return "stage"
    if "FA模型" in content or "faMode" in content:
        return "fa"
    return None


def parse_api_value(raw: str) -> Optional[int]:
    value = raw.strip().strip('"').strip("'")
    m = re.search(r"\((\d+)\)", value)
    if m:
        return int(m.group(1))
    m = re.search(r"\b(\d+)\b", value)
    if m:
        return int(m.group(1))
    return None


def parse_file(path: Path, root: Path) -> FileResult:
    text = path.read_text(encoding="utf-8", errors="ignore")
    values: Dict[str, int] = {}
    for key, pattern in API_PATTERNS.items():
        m = pattern.search(text)
        if m:
            parsed = parse_api_value(m.group(1))
            if parsed is not None:
                values[key] = parsed
    model_hint = infer_model_hint(path, text)
    return FileResult(path=str(path.relative_to(root)), model_hint=model_hint, api_values=values)


def resolve_model(results: List[FileResult]) -> str:
    hints = [r.model_hint for r in results if r.model_hint]
    if not hints:
        return "unknown"
    if "stage" in hints and "fa" in hints:
        return "mixed"
    return hints[0]


def resolve_target_api(results: List[FileResult]) -> Optional[int]:
    for key in PRIORITY:
        vals = [r.api_values[key] for r in results if key in r.api_values]
        if vals:
            return max(vals)
    return None


def render_text(root: Path, results: List[FileResult], model: str, target_api: Optional[int]) -> str:
    lines: List[str] = []
    lines.append(f"root: {root}")
    lines.append(f"model: {model}")
    lines.append(f"target_api: {target_api if target_api is not None else 'unknown'}")
    if target_api is None:
        lines.append("fallback_api: 17")
        lines.append("assumption_required: true")
    else:
        lines.append("assumption_required: false")
    lines.append("files:")
    if not results:
        lines.append("  - (none)")
        return "\n".join(lines)
    for r in results:
        lines.append(f"  - {r.path}")
        lines.append(f"    model_hint: {r.model_hint or 'none'}")
        if r.api_values:
            for k in PRIORITY:
                if k in r.api_values:
                    lines.append(f"    {k}: {r.api_values[k]}")
        else:
            lines.append("    api_keys: none")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect HarmonyOS model/API from local config files.")
    parser.add_argument("--root", default=".", help="Project root path.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    files = discover_files(root)
    results = [parse_file(p, root) for p in files]
    model = resolve_model(results)
    target_api = resolve_target_api(results)

    payload = {
        "root": str(root),
        "model": model,
        "target_api": target_api,
        "fallback_api": 17 if target_api is None else None,
        "assumption_required": target_api is None,
        "files": [
            {
                "path": r.path,
                "model_hint": r.model_hint,
                "api_values": r.api_values,
            }
            for r in results
        ],
    }

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(render_text(root, results, model, target_api))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
