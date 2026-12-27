#!/usr/bin/env python3
"""Check structural consistency of a Simple Spec tasks.md file.

This command never executes validation commands from Markdown. It checks only
identifiers, dependency references, task subtasks, and recorded evidence.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TASK_RE = re.compile(r"^\s*-\s*\[[ xX]\]\s*(T\d+)\s+[—-]\s+.+$")
DEP_RE = re.compile(r"^\s*-\s*Depends on:\s*(.*?)\s*$", re.IGNORECASE)
CHECKBOX_RE = re.compile(r"^\s*-\s*\[([ xX])\]\s+(.+?)\s*$")
EVIDENCE_RE = re.compile(r"\bEvidence\s*:", re.IGNORECASE)
VALIDATION_RE = re.compile(r"\b(validat(?:e|es|ed|ion)|verify|verifies|verified|test|tests|tested)\b", re.IGNORECASE)
IMPLEMENT_RE = re.compile(r"\b(implement|implements|implemented|build|create|add|update|refactor)\b", re.IGNORECASE)


def inspect(text: str) -> list[str]:
    errors: list[str] = []
    tasks: dict[str, dict[str, object]] = {}
    current: str | None = None
    for line_no, line in enumerate(text.splitlines(), 1):
        match = TASK_RE.match(line)
        if match:
            task_id = match.group(1)
            if task_id in tasks:
                errors.append(f"line {line_no}: duplicate task ID {task_id}")
            tasks[task_id] = {"dependencies": [], "implementation": [], "validation": []}
            current = task_id
            continue
        if current is None:
            continue
        dep = DEP_RE.match(line)
        if dep:
            raw = dep.group(1)
            if raw.lower() == "none":
                tasks[current]["dependencies"] = []
            else:
                tasks[current]["dependencies"] = re.findall(r"T\d+", raw)
            continue
        checkbox = CHECKBOX_RE.match(line)
        if checkbox and line.startswith((" ", "\t")):
            checked, description = checkbox.groups()
            item = {"checked": checked.lower() == "x", "line": line_no, "description": description}
            if VALIDATION_RE.search(description):
                tasks[current]["validation"].append(item)
            elif IMPLEMENT_RE.search(description):
                tasks[current]["implementation"].append(item)
    if not tasks:
        return ["no task entries found (expected '- [ ] T01 — Task description')"]

    known = set(tasks)
    for task_id, task in tasks.items():
        for dep in task["dependencies"]:
            if dep not in known:
                errors.append(f"{task_id}: dependency {dep} does not exist")
            if dep == task_id:
                errors.append(f"{task_id}: task cannot depend on itself")
        if not task["implementation"]:
            errors.append(f"{task_id}: no implementation subtask found")
        if not task["validation"]:
            errors.append(f"{task_id}: no validation subtask found")
        for item in task["validation"]:
            if item["checked"] and not EVIDENCE_RE.search(text.splitlines()[item["line"] - 1] + "\n" + (
                text.splitlines()[item["line"]] if item["line"] < len(text.splitlines()) else ""
            )):
                errors.append(f"{task_id}: completed validation subtask on line {item['line']} has no inline or following-line Evidence:")

    visiting: set[str] = set()
    visited: set[str] = set()
    def visit(node: str) -> None:
        if node in visiting:
            errors.append(f"dependency cycle includes {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in tasks[node]["dependencies"]:
            if dep in known:
                visit(dep)
        visiting.remove(node)
        visited.add(node)
    for task_id in tasks:
        visit(task_id)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tasks_file", type=Path, help="path to the selected tasks.md")
    args = parser.parse_args()
    try:
        content = args.tasks_file.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: cannot read {args.tasks_file}: {exc}")
        return 1
    errors = inspect(content)
    if errors:
        print("FAIL: Simple Spec task structure")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: task IDs, dependencies, implementation/validation subtasks, and recorded validation evidence are structurally consistent.")
    print("UNVERIFIED: this check does not run project tests or establish that the implementation meets requirements.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
