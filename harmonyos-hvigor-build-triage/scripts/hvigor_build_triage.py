#!/usr/bin/env python3
"""Run or analyze hvigor build logs and summarize actionable errors."""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import shlex
import subprocess
import sys
from typing import List


ANSI_PATTERN = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
CONTROL_PATTERN = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")

PRIMARY_ERROR_PATTERNS = [
    re.compile(r"\bBUILD FAILED\b", re.IGNORECASE),
    re.compile(r"^\s*\[ERROR\]", re.IGNORECASE),
    re.compile(r"^\s*ERROR[:\s]", re.IGNORECASE),
    re.compile(r"\bhvigor\b.*\bERROR:\b", re.IGNORECASE),
    re.compile(r"\bFAILURE:\b", re.IGNORECASE),
    re.compile(r"\bexecution failed\b", re.IGNORECASE),
    re.compile(r"unable to locate a java runtime", re.IGNORECASE),
]

DIAGNOSTIC_PATTERNS = [
    re.compile(r"\.(ets|ts|js|json5|java|kt|cpp|cc|h|xml):\d+(?::\d+)?", re.IGNORECASE),
    re.compile(r"\bis not assignable to\b", re.IGNORECASE),
    re.compile(r"\bcannot find module\b", re.IGNORECASE),
    re.compile(r"\bcannot find name\b", re.IGNORECASE),
    re.compile(r"\bproperty\b.*\bdoes not exist\b", re.IGNORECASE),
    re.compile(r"\bArkTS\b.*\berror\b", re.IGNORECASE),
]

NOISE_PATTERNS = [
    re.compile(r"^\s*at\s+/", re.IGNORECASE),
    re.compile(r"\?commonjs-(proxy|exports)$", re.IGNORECASE),
    re.compile(r"logger->", re.IGNORECASE),
    re.compile(r"^\s*\* Try:\s*$", re.IGNORECASE),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run hvigor build and triage errors")
    parser.add_argument("--project-root", default="", help="HarmonyOS project root")
    parser.add_argument(
        "--command",
        default="hvigorw assembleApp --no-daemon --no-stacktrace",
        help="Build command executed in project root",
    )
    parser.add_argument("--log-file", default="", help="Optional explicit log file path")
    parser.add_argument("--analyze-log", default="", help="Analyze existing log file without running build")
    parser.add_argument("--max-findings", type=int, default=20, help="Max error lines to show")
    parser.add_argument("--stream-log", action="store_true", help="Stream build output while running")
    return parser.parse_args()


def normalize_line(line: str) -> str:
    line = ANSI_PATTERN.sub("", line)
    line = CONTROL_PATTERN.sub("", line)
    return line.rstrip()


def is_noise(line: str) -> bool:
    if not line.strip():
        return True
    return any(pattern.search(line) for pattern in NOISE_PATTERNS)


def is_warning_only(line: str) -> bool:
    upper = line.upper()
    return "WARN" in upper and "ERROR" not in upper


def is_primary_error(line: str) -> bool:
    return any(pattern.search(line) for pattern in PRIMARY_ERROR_PATTERNS)


def is_diagnostic(line: str) -> bool:
    return any(pattern.search(line) for pattern in DIAGNOSTIC_PATTERNS)


def dedupe(lines: List[str]) -> List[str]:
    seen = set()
    result: List[str] = []
    for line in lines:
        key = " ".join(line.strip().split())
        if not key or key in seen:
            continue
        seen.add(key)
        result.append(line)
    return result


def cleanup_line(line: str) -> str:
    if re.search(r"/@[^/]+\+error@", line):
        return ""
    if line.lower().endswith("string.json"):
        return ""
    return line


def extract_findings(log_lines: List[str], max_findings: int) -> List[str]:
    primary_hits: List[str] = []
    diagnostic_hits: List[str] = []
    normalized = [normalize_line(line) for line in log_lines]

    for i, line in enumerate(normalized):
        if is_noise(line) or is_warning_only(line):
            continue

        if is_primary_error(line):
            primary_hits.append(line)
            for j in range(i + 1, min(i + 5, len(normalized))):
                next_line = normalized[j]
                if is_noise(next_line):
                    continue
                if is_primary_error(next_line):
                    break
                if is_warning_only(next_line):
                    continue
                if next_line.startswith("Detail:") or next_line.startswith("The operation") or next_line.startswith("Please"):
                    primary_hits.append(next_line)
            continue

        if is_diagnostic(line):
            diagnostic_hits.append(line)

    ordered = dedupe([cleanup_line(line) for line in primary_hits] + [cleanup_line(line) for line in diagnostic_hits])
    filtered = [line for line in ordered if line]
    return filtered[:max_findings]


def suggest_fixes(log_text: str) -> List[str]:
    lower = log_text.lower()
    suggestions: List[str] = []

    if "unable to locate a java runtime" in lower or "java runtime" in lower:
        suggestions.append("安装并配置 JDK（建议 JDK17），确认 `java -version` 可用，并设置 `JAVA_HOME` 与 PATH 后重试。")

    if "cannot find module" in lower or "module not found" in lower:
        suggestions.append("检查 import 路径与 ohpm 依赖，执行 `ohpm install` 后重编译。")

    if "is not assignable to" in lower:
        suggestions.append("按报错位置修正 ArkTS 类型：避免把 `null/undefined` 或错误联合类型传给严格参数。")

    if "property" in lower and "does not exist" in lower:
        suggestions.append("核对对象类型声明与字段名，保证接口定义和调用一致。")

    if "arkts-no-any-unknown" in lower:
        suggestions.append("将 `any/unknown` 改为具体类型，满足 ArkTS 严格检查。")

    if "sign" in lower or "keystore" in lower or "certificate" in lower:
        suggestions.append("检查签名配置（证书/密码/profile）及目标 product 的签名参数。")

    if "duplicate dependency" in lower:
        suggestions.append("清理重复依赖并统一版本，必要时先 `hvigorw clean --no-daemon` 再构建。")

    if not suggestions:
        suggestions.append("从首条错误开始定位；若信息不足，追加 `--stacktrace` 重新构建获取完整栈。")

    return suggestions


def run_build(project_root: pathlib.Path, command: str, log_file: pathlib.Path, stream_log: bool) -> int:
    command_parts = shlex.split(command)

    print("[INFO] Running command:")
    print(f"       {command}")
    print(f"[INFO] Project root: {project_root}")
    print(f"[INFO] Log file: {log_file}")

    with log_file.open("w", encoding="utf-8", errors="ignore") as fp:
        process = subprocess.Popen(
            command_parts,
            cwd=str(project_root),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="ignore",
            bufsize=1,
        )

        assert process.stdout is not None
        for line in process.stdout:
            if stream_log:
                sys.stdout.write(line)
            fp.write(line)

        process.wait()
        return process.returncode


def main() -> int:
    args = parse_args()

    if args.analyze_log:
        log_file = pathlib.Path(args.analyze_log).expanduser().resolve()
        if not log_file.exists():
            print(f"[FATAL] log file not found: {log_file}")
            return 2
        exit_code = -1
    else:
        if not args.project_root:
            print("[FATAL] --project-root is required when not using --analyze-log")
            return 2
        project_root = pathlib.Path(args.project_root).expanduser().resolve()
        if not project_root.exists():
            print(f"[FATAL] project root not found: {project_root}")
            return 2

        timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        log_file = pathlib.Path(args.log_file).expanduser() if args.log_file else pathlib.Path(f"/tmp/hvigor-build-{timestamp}.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        exit_code = run_build(project_root, args.command, log_file, args.stream_log)

    log_text = log_file.read_text(encoding="utf-8", errors="ignore")
    log_lines = log_text.splitlines()
    findings = extract_findings(log_lines, args.max_findings)
    suggestions = suggest_fixes(log_text)

    print("\n===== HVIGOR BUILD TRIAGE =====")
    if args.analyze_log:
        print("Build exit code: (analyze-only)")
    else:
        print(f"Build exit code: {exit_code}")
    print(f"Log path: {log_file}")

    print("\nTop findings:")
    if findings:
        for idx, line in enumerate(findings, 1):
            print(f"{idx}. {line}")
    else:
        print("1. 未提取到明确错误行；建议使用 `--stacktrace` 重新构建。")

    print("\nSuggested fixes:")
    for idx, suggestion in enumerate(suggestions, 1):
        print(f"{idx}. {suggestion}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
