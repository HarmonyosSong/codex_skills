#!/usr/bin/env python3
"""
Distributed ArkTS/ArkUI code review orchestrator.

Usage:
  orchestrate_arkts_review.py init --module <name> [--root <path>] [--out .orchestrator]
  orchestrate_arkts_review.py init --path <dir> [--root <path>] [--out .orchestrator]
  orchestrate_arkts_review.py run [--out .orchestrator] [--cli "codex"] [--prompt-flag -p]
                                   [--max-concurrency 3] [--timeout 900] [--max-retries 2]
  orchestrate_arkts_review.py all --module <name> ... (or --path <dir> ...)
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
import textwrap
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional

EXCLUDE_DIRS = {
    ".git",
    ".orchestrator",
    "node_modules",
    "oh_modules",
    "build",
    "dist",
}

STATUS_PENDING = "PENDING"
STATUS_RUNNING = "RUNNING"
STATUS_RETRYING = "RETRYING"
STATUS_COMPLETED = "COMPLETED"
STATUS_FAILED = "FAILED"


@dataclass
class Task:
    task_id: str
    name: str
    agent: str
    prompt_file: Path
    result_file: Path
    status: str = STATUS_PENDING


def _is_excluded(path: Path) -> bool:
    return any(part in EXCLUDE_DIRS for part in path.parts)


def _find_module_dir(root: Path, module_name: str) -> Path:
    matches: List[Path] = []
    for dirpath, dirnames, _ in os.walk(root):
        dirpath_path = Path(dirpath)
        if _is_excluded(dirpath_path):
            dirnames[:] = []
            continue
        for dirname in list(dirnames):
            if dirname in EXCLUDE_DIRS:
                dirnames.remove(dirname)
        if dirpath_path.name == module_name:
            matches.append(dirpath_path)
    if not matches:
        raise FileNotFoundError(f"No module directory named '{module_name}' under {root}")
    if len(matches) > 1:
        joined = "\n".join(str(p) for p in matches)
        raise RuntimeError(
            f"Multiple module directories named '{module_name}' found:\n{joined}\n"
            "Provide --path instead."
        )
    return matches[0]


def _collect_ets_files(module_path: Path) -> List[Path]:
    files: List[Path] = []
    for path in module_path.rglob("*.ets"):
        if _is_excluded(path):
            continue
        if path.is_file():
            files.append(path)
    return sorted(files)


def _relpath(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def _load_output_template() -> str:
    template_path = Path(__file__).resolve().parent.parent / "references" / "output-template.md"
    if not template_path.exists():
        raise FileNotFoundError(f"Missing output template: {template_path}")
    return template_path.read_text(encoding="utf-8")


def _write_status(out_dir: Path, tasks: Iterable[Task]) -> None:
    status_path = out_dir / "status.json"
    status_md_path = out_dir / "status.md"
    data = {
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "tasks": [
            {
                "task_id": t.task_id,
                "name": t.name,
                "agent": t.agent,
                "status": t.status,
                "prompt_file": str(t.prompt_file),
                "result_file": str(t.result_file),
            }
            for t in tasks
        ],
    }
    status_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    lines = [
        "| Task ID | Agent | Name | Status | Result |",
        "| --- | --- | --- | --- | --- |",
    ]
    for t in tasks:
        lines.append(
            f"| {t.task_id} | {t.agent} | {t.name} | {t.status} | {t.result_file} |"
        )
    status_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _common_prompt_header(module_path: Path, root: Path, files_list_path: Path) -> str:
    return textwrap.dedent(
        f"""
        You are an agent in a distributed ArkTS/ArkUI code review.
        Scope:
        - Module: {module_path}
        - Repo root: {root}
        - File list: {files_list_path} (one path per line)

        Rules:
        - Only scan .ets files from the file list.
        - Use evidence from files. Use repo-relative paths when possible.
        - Evidence format: `path/to/file.ets:line` + a code snippet (<= 5 lines).
        - Do not speculate. If you cannot locate evidence, write "evidence insufficient/unable to locate".
        - Suggested commands:
          - rg --files -g '*.ets' <module-path>
          - nl -ba path/to/file.ets | sed -n 'start,endp'
        - Output Markdown only.
        """
    ).strip()


def _readability_prompt(module_path: Path, root: Path, files_list_path: Path) -> str:
    header = _common_prompt_header(module_path, root, files_list_path)
    return (
        header
        + "\n\n"
        + textwrap.dedent(
            """
            Focus: readability and maintainability.
            Deliverable format:

            # Agent Summary
            ## Strengths
            - readability:
              - ...
            - maintainability:
              - ...
            ## Weaknesses
            - readability:
              - ...
            - maintainability:
              - ...

            ## Findings (JSON)
            [
              {
                "priority": "P0|P1|P2",
                "title": "...",
                "description": "...",
                "impact": "...",
                "evidence": "`path/to/file.ets:line` + snippet",
                "fix": "...",
                "dimension": "readability|maintainability",
                "language_risk": "none"
              }
            ]
            """
        ).strip()
    )


def _reliability_prompt(module_path: Path, root: Path, files_list_path: Path) -> str:
    header = _common_prompt_header(module_path, root, files_list_path)
    return (
        header
        + "\n\n"
        + textwrap.dedent(
            """
            Focus: reliability and ArkTS language risks (null pointer, exception handling, type safety).
            Deliverable format:

            # Agent Summary
            ## Strengths
            - reliability:
              - ...
            - arkts:
              - ...
            ## Weaknesses
            - reliability:
              - ...
            - arkts:
              - ...

            ## Findings (JSON)
            [
              {
                "priority": "P0|P1|P2",
                "title": "...",
                "description": "...",
                "impact": "...",
                "evidence": "`path/to/file.ets:line` + snippet",
                "fix": "...",
                "dimension": "reliability|arkts",
                "language_risk": "null-pointer|exception-handling|type-safety|none"
              }
            ]
            """
        ).strip()
    )


def _performance_prompt(module_path: Path, root: Path, files_list_path: Path) -> str:
    header = _common_prompt_header(module_path, root, files_list_path)
    return (
        header
        + "\n\n"
        + textwrap.dedent(
            """
            Focus: performance and complexity (rendering, state updates, memory, time complexity).
            Deliverable format:

            # Agent Summary
            ## Strengths
            - performance:
              - ...
            ## Weaknesses
            - performance:
              - ...

            ## Findings (JSON)
            [
              {
                "priority": "P0|P1|P2",
                "title": "...",
                "description": "...",
                "impact": "...",
                "evidence": "`path/to/file.ets:line` + snippet",
                "fix": "...",
                "dimension": "performance",
                "language_risk": "none"
              }
            ]
            """
        ).strip()
    )


def _aggregate_prompt(
    module_path: Path,
    root: Path,
    files_list_path: Path,
    results_dir: Path,
    template_text: str,
) -> str:
    header = _common_prompt_header(module_path, root, files_list_path)
    results = "\n".join(
        [
            f"- {results_dir / 'agent-01-result.md'}",
            f"- {results_dir / 'agent-02-result.md'}",
            f"- {results_dir / 'agent-03-result.md'}",
        ]
    )
    return (
        header
        + "\n\n"
        + textwrap.dedent(
            f"""
            You are the aggregator. Read the agent results:
            {results}

            Requirements:
            - Final output must be Markdown and must follow the exact template below.
            - Order issues by priority (P0 > P1 > P2).
            - Every issue must include description, impact, evidence, fix, dimension, and language risk.
            - If evidence is missing, write "evidence insufficient/unable to locate".
            - Do not invent facts or issues not supported by evidence.
            - Fill all required sections, even if some entries say "evidence insufficient/unable to locate".

            Template (must follow exactly):
            {template_text}
            """
        ).strip()
    )


def _write_prompts(
    out_dir: Path,
    module_path: Path,
    root: Path,
    files_list_path: Path,
    results_dir: Path,
) -> List[Task]:
    tasks_dir = out_dir / "agent_tasks"
    tasks_dir.mkdir(parents=True, exist_ok=True)

    agent_01 = Task(
        task_id="T-01",
        name="Readability & maintainability review",
        agent="agent-01",
        prompt_file=tasks_dir / "agent-01-readability.md",
        result_file=results_dir / "agent-01-result.md",
    )
    agent_02 = Task(
        task_id="T-02",
        name="Reliability & ArkTS language review",
        agent="agent-02",
        prompt_file=tasks_dir / "agent-02-reliability.md",
        result_file=results_dir / "agent-02-result.md",
    )
    agent_03 = Task(
        task_id="T-03",
        name="Performance & complexity review",
        agent="agent-03",
        prompt_file=tasks_dir / "agent-03-performance.md",
        result_file=results_dir / "agent-03-result.md",
    )
    agent_04 = Task(
        task_id="T-04",
        name="Aggregate final report",
        agent="agent-04",
        prompt_file=tasks_dir / "agent-04-aggregate.md",
        result_file=out_dir / "final_report.md",
    )

    agent_01.prompt_file.write_text(
        _readability_prompt(module_path, root, files_list_path), encoding="utf-8"
    )
    agent_02.prompt_file.write_text(
        _reliability_prompt(module_path, root, files_list_path), encoding="utf-8"
    )
    agent_03.prompt_file.write_text(
        _performance_prompt(module_path, root, files_list_path), encoding="utf-8"
    )
    agent_04.prompt_file.write_text(
        _aggregate_prompt(
            module_path,
            root,
            files_list_path,
            results_dir,
            _load_output_template(),
        ),
        encoding="utf-8",
    )

    return [agent_01, agent_02, agent_03, agent_04]


def _ensure_cli(cli: str) -> List[str]:
    args = shlex.split(cli)
    if not args:
        raise RuntimeError("CLI command is empty")
    if shutil.which(args[0]) is None:
        raise RuntimeError(f"CLI command not found: {args[0]}")
    return args


def _run_single_task(
    task: Task,
    cli_args: List[str],
    prompt_flag: str,
    timeout: int,
    max_retries: int,
    logs_dir: Path,
    tasks: List[Task],
    out_dir: Path,
) -> bool:
    task.status = STATUS_RUNNING
    _write_status(out_dir, tasks)
    prompt_text = task.prompt_file.read_text(encoding="utf-8")

    for attempt in range(max_retries + 1):
        if attempt > 0:
            task.status = STATUS_RETRYING
            _write_status(out_dir, tasks)
            time.sleep(5 * attempt)
        cmd = cli_args + [prompt_flag, prompt_text]
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            (logs_dir / f"{task.agent}.err").write_text(
                f"Timeout after {timeout}s\n", encoding="utf-8"
            )
            continue

        task.result_file.write_text(result.stdout or "", encoding="utf-8")
        if result.returncode == 0 and (result.stdout or "").strip():
            task.status = STATUS_COMPLETED
            _write_status(out_dir, tasks)
            return True

        (logs_dir / f"{task.agent}.err").write_text(
            (result.stderr or "Non-zero exit without stderr.") + "\n",
            encoding="utf-8",
        )

    task.status = STATUS_FAILED
    _write_status(out_dir, tasks)
    return False


def cmd_init(args: argparse.Namespace) -> None:
    root = Path(args.root).resolve()
    if args.module and args.path:
        raise RuntimeError("Use either --module or --path, not both.")
    if not args.module and not args.path:
        raise RuntimeError("Provide --module or --path.")

    if args.path:
        module_path = Path(args.path).resolve()
    else:
        module_path = _find_module_dir(root, args.module)

    if not module_path.exists():
        raise FileNotFoundError(f"Module path not found: {module_path}")

    out_dir = Path(args.out).resolve()
    if out_dir.exists():
        if not args.force:
            raise RuntimeError(
                f"{out_dir} already exists. Use --force to overwrite."
            )
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "input").mkdir(parents=True, exist_ok=True)
    (out_dir / "results").mkdir(parents=True, exist_ok=True)
    (out_dir / "logs").mkdir(parents=True, exist_ok=True)

    files = _collect_ets_files(module_path)
    if not files:
        raise RuntimeError(f"No .ets files found under {module_path}")

    files_list_path = out_dir / "input" / "files.txt"
    files_list_path.write_text(
        "\n".join(_relpath(p, root) for p in files) + "\n",
        encoding="utf-8",
    )

    context_path = out_dir / "input" / "context.md"
    context_path.write_text(
        textwrap.dedent(
            f"""
            Module: {module_path}
            Repo root: {root}
            Files list: {files_list_path}
            Excluded dirs: {", ".join(sorted(EXCLUDE_DIRS))}
            """
        ).strip()
        + "\n",
        encoding="utf-8",
    )

    tasks = _write_prompts(out_dir, module_path, root, files_list_path, out_dir / "results")
    _write_status(out_dir, tasks)
    print(f"Initialized orchestrator in {out_dir}")


def cmd_run(args: argparse.Namespace) -> None:
    out_dir = Path(args.out).resolve()
    if not out_dir.exists():
        raise FileNotFoundError(f"{out_dir} not found. Run init first.")

    results_dir = out_dir / "results"
    logs_dir = out_dir / "logs"
    tasks_dir = out_dir / "agent_tasks"
    if not tasks_dir.exists():
        raise FileNotFoundError(f"Missing tasks dir: {tasks_dir}")

    tasks = [
        Task(
            task_id="T-01",
            name="Readability & maintainability review",
            agent="agent-01",
            prompt_file=tasks_dir / "agent-01-readability.md",
            result_file=results_dir / "agent-01-result.md",
        ),
        Task(
            task_id="T-02",
            name="Reliability & ArkTS language review",
            agent="agent-02",
            prompt_file=tasks_dir / "agent-02-reliability.md",
            result_file=results_dir / "agent-02-result.md",
        ),
        Task(
            task_id="T-03",
            name="Performance & complexity review",
            agent="agent-03",
            prompt_file=tasks_dir / "agent-03-performance.md",
            result_file=results_dir / "agent-03-result.md",
        ),
        Task(
            task_id="T-04",
            name="Aggregate final report",
            agent="agent-04",
            prompt_file=tasks_dir / "agent-04-aggregate.md",
            result_file=out_dir / "final_report.md",
        ),
    ]

    cli_args = _ensure_cli(args.cli)
    max_concurrency = args.max_concurrency
    if max_concurrency < 2 or max_concurrency > 4:
        raise RuntimeError("max-concurrency must be between 2 and 4")

    _write_status(out_dir, tasks)
    analysis_tasks = tasks[:3]
    with ThreadPoolExecutor(max_workers=max_concurrency) as executor:
        futures = {
            executor.submit(
                _run_single_task,
                task,
                cli_args,
                args.prompt_flag,
                args.timeout,
                args.max_retries,
                logs_dir,
                tasks,
                out_dir,
            ): task
            for task in analysis_tasks
        }
        for future in as_completed(futures):
            future.result()

    _run_single_task(
        tasks[3],
        cli_args,
        args.prompt_flag,
        args.timeout,
        args.max_retries,
        logs_dir,
        tasks,
        out_dir,
    )
    print(f"Final report: {out_dir / 'final_report.md'}")


def cmd_all(args: argparse.Namespace) -> None:
    cmd_init(args)
    cmd_run(args)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Initialize .orchestrator files")
    init_parser.add_argument("--module", help="Module directory name")
    init_parser.add_argument("--path", help="Module directory path")
    init_parser.add_argument("--root", default=".", help="Repo root (default: .)")
    init_parser.add_argument("--out", default=".orchestrator", help="Output dir")
    init_parser.add_argument("--force", action="store_true", help="Overwrite output dir")
    init_parser.set_defaults(func=cmd_init)

    run_parser = subparsers.add_parser("run", help="Run tasks in parallel")
    run_parser.add_argument("--out", default=".orchestrator", help="Output dir")
    run_parser.add_argument("--cli", default="codex", help='CLI command, e.g. "codex"')
    run_parser.add_argument("--prompt-flag", default="-p", help="Prompt flag, e.g. -p")
    run_parser.add_argument("--max-concurrency", type=int, default=3)
    run_parser.add_argument("--timeout", type=int, default=900)
    run_parser.add_argument("--max-retries", type=int, default=2)
    run_parser.set_defaults(func=cmd_run)

    all_parser = subparsers.add_parser("all", help="Init + run")
    all_parser.add_argument("--module", help="Module directory name")
    all_parser.add_argument("--path", help="Module directory path")
    all_parser.add_argument("--root", default=".", help="Repo root (default: .)")
    all_parser.add_argument("--out", default=".orchestrator", help="Output dir")
    all_parser.add_argument("--force", action="store_true", help="Overwrite output dir")
    all_parser.add_argument("--cli", default="codex", help='CLI command, e.g. "codex"')
    all_parser.add_argument("--prompt-flag", default="-p", help="Prompt flag, e.g. -p")
    all_parser.add_argument("--max-concurrency", type=int, default=3)
    all_parser.add_argument("--timeout", type=int, default=900)
    all_parser.add_argument("--max-retries", type=int, default=2)
    all_parser.set_defaults(func=cmd_all)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
