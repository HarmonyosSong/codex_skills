#!/usr/bin/env python3
"""
Regression tests for harmonyos-arkts-coding built-in scripts.

Covered scripts:
- detect_harmonyos_target.py
- arkts_guardrail_check.py

Usage:
  python3 scripts/run_regression_tests.py
  python3 scripts/run_regression_tests.py --verbose
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List


SCRIPT_DIR = Path(__file__).resolve().parent
DETECT_SCRIPT = SCRIPT_DIR / "detect_harmonyos_target.py"
GUARDRAIL_SCRIPT = SCRIPT_DIR / "arkts_guardrail_check.py"


@dataclass
class CaseResult:
    name: str
    passed: bool
    message: str


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def write_files(root: Path, files: Dict[str, str]) -> None:
    for relative, content in files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")


def run_python(script: Path, args: List[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        ["python3", str(script), *args],
        cwd=str(cwd),
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )


def parse_json_output(proc: subprocess.CompletedProcess[str], context: str) -> dict:
    assert_true(proc.returncode == 0, f"{context} expected rc=0, got rc={proc.returncode}, stderr={proc.stderr}")
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"{context} output is not valid JSON: {exc}; stdout={proc.stdout}") from exc


def case_detect_stage_api17() -> None:
    with tempfile.TemporaryDirectory(prefix="skill-reg-detect-stage-") as td:
        root = Path(td)
        write_files(
            root,
            {
                "build-profile.json5": """
                {
                  "app": {
                    "products": [
                      {
                        "name": "default",
                        "targetSdkVersion": "5.0.5(17)",
                        "compileSdkVersion": "5.0.5(17)"
                      }
                    ]
                  }
                }
                """,
                "features/classroom/src/main/module.json5": """
                {
                  "module": {
                    "name": "classroom"
                  }
                }
                """,
            },
        )

        proc = run_python(DETECT_SCRIPT, ["--root", str(root), "--json"], root)
        payload = parse_json_output(proc, "detect_stage_api17")

        assert_true(payload["model"] == "stage", f"expected model=stage, got {payload['model']}")
        assert_true(payload["target_api"] == 17, f"expected target_api=17, got {payload['target_api']}")
        assert_true(payload["assumption_required"] is False, "expected assumption_required=false")


def case_detect_fallback_api() -> None:
    with tempfile.TemporaryDirectory(prefix="skill-reg-detect-fallback-") as td:
        root = Path(td)
        write_files(
            root,
            {
                "entry/src/main/module.json5": """
                {
                  "module": {
                    "name": "entry"
                  }
                }
                """,
            },
        )

        proc = run_python(DETECT_SCRIPT, ["--root", str(root), "--json"], root)
        payload = parse_json_output(proc, "detect_fallback_api")

        assert_true(payload["model"] == "stage", f"expected model=stage, got {payload['model']}")
        assert_true(payload["target_api"] is None, f"expected target_api=null, got {payload['target_api']}")
        assert_true(payload["fallback_api"] == 17, f"expected fallback_api=17, got {payload['fallback_api']}")
        assert_true(payload["assumption_required"] is True, "expected assumption_required=true")


def case_detect_mixed_model() -> None:
    with tempfile.TemporaryDirectory(prefix="skill-reg-detect-mixed-") as td:
        root = Path(td)
        write_files(
            root,
            {
                "entry/src/main/module.json5": """{ "module": { "name": "entry" } }""",
                "legacy/config.json": """{ "module": { "name": "legacy" } }""",
            },
        )

        proc = run_python(DETECT_SCRIPT, ["--root", str(root), "--json"], root)
        payload = parse_json_output(proc, "detect_mixed_model")
        assert_true(payload["model"] == "mixed", f"expected model=mixed, got {payload['model']}")


def case_guardrail_clean() -> None:
    with tempfile.TemporaryDirectory(prefix="skill-reg-guard-clean-") as td:
        root = Path(td)
        write_files(
            root,
            {
                "src/main/ets/Index.ets": """
                @Entry
                @ComponentV2
                struct Index {
                  build() {
                    Column() {
                      Text('ok')
                    }
                  }
                }
                """
            },
        )

        proc = run_python(GUARDRAIL_SCRIPT, ["--root", str(root), "--json"], root)
        payload = parse_json_output(proc, "guardrail_clean")

        assert_true(payload["summary"]["error"] == 0, f"expected error=0, got {payload['summary']['error']}")
        assert_true(payload["summary"]["warning"] == 0, f"expected warning=0, got {payload['summary']['warning']}")


def case_guardrail_errors_and_fail_code() -> None:
    with tempfile.TemporaryDirectory(prefix="skill-reg-guard-bad-") as td:
        root = Path(td)
        write_files(
            root,
            {
                "src/main/ets/BadCase.ets": """
                // @ts-ignore
                @Entry
                @Component
                struct BadCase {
                  @State count: number = 0
                  build() {
                    let bad: any = this.count
                    Column() {
                      Text(`${bad}`)
                    }
                  }
                }
                """
            },
        )

        json_proc = run_python(
            GUARDRAIL_SCRIPT,
            ["--root", str(root), "--json", "--max-findings", "2"],
            root,
        )
        payload = parse_json_output(json_proc, "guardrail_errors_and_fail_code_json")

        assert_true(payload["summary"]["error"] >= 1, "expected at least one error finding")
        assert_true(payload["summary"]["warning"] >= 1, "expected at least one warning finding")
        assert_true(payload["truncated"] is True, "expected truncated=true when max-findings=2")
        assert_true(
            len(payload["visible_findings"]) == 2,
            f"expected visible_findings length=2, got {len(payload['visible_findings'])}",
        )

        fail_proc = run_python(
            GUARDRAIL_SCRIPT,
            ["--root", str(root), "--fail-on-error"],
            root,
        )
        assert_true(
            fail_proc.returncode == 2,
            f"expected fail-on-error rc=2, got rc={fail_proc.returncode}; stderr={fail_proc.stderr}",
        )


def run_case(name: str, fn: Callable[[], None], verbose: bool) -> CaseResult:
    try:
        fn()
        return CaseResult(name=name, passed=True, message="ok")
    except Exception as exc:  # noqa: BLE001
        if verbose:
            return CaseResult(name=name, passed=False, message=f"{type(exc).__name__}: {exc}")
        return CaseResult(name=name, passed=False, message=str(exc))


def main() -> int:
    parser = argparse.ArgumentParser(description="Run regression tests for harmonyos-arkts-coding scripts.")
    parser.add_argument("--verbose", action="store_true", help="Show detailed failure messages.")
    args = parser.parse_args()

    cases: List[tuple[str, Callable[[], None]]] = [
        ("detect_stage_api17", case_detect_stage_api17),
        ("detect_fallback_api", case_detect_fallback_api),
        ("detect_mixed_model", case_detect_mixed_model),
        ("guardrail_clean", case_guardrail_clean),
        ("guardrail_errors_and_fail_code", case_guardrail_errors_and_fail_code),
    ]

    results = [run_case(name, fn, args.verbose) for name, fn in cases]
    passed = [r for r in results if r.passed]
    failed = [r for r in results if not r.passed]

    for r in results:
        status = "PASS" if r.passed else "FAIL"
        print(f"[{status}] {r.name} - {r.message}")

    print(f"summary: passed={len(passed)} failed={len(failed)} total={len(results)}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
