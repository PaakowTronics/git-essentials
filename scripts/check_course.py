#!/usr/bin/env python3
"""Lightweight structural checks for the Git Essentials course."""

from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LESSON_RE = re.compile(r"^(\d{2})-[a-z0-9-]+$")
LAB_RE = re.compile(r"^(\d{2})-[a-z0-9-]+$")
LINK_RE = re.compile(r"\]\(([^)]+)\)")
H1_RE = re.compile(r"^# ")

BOILERPLATE = (
    "In this section, treat",
    "Imagine a teammate asks you to deal with a problem involving",
    "Perform the exercise deliberately",
)

errors: list[str] = []


def rel(path: str) -> str:
    return os.path.relpath(path, ROOT)


def lesson_dirs() -> list[str]:
    return sorted(
        name
        for name in os.listdir(ROOT)
        if os.path.isdir(os.path.join(ROOT, name)) and LESSON_RE.match(name)
    )


def check_lessons() -> None:
    lessons = lesson_dirs()
    numbers = [int(name[:2]) for name in lessons]
    expected = list(range(1, len(lessons) + 1))
    if numbers != expected:
        errors.append(f"lesson numbers are not contiguous: {numbers}")

    for name in lessons:
        directory = os.path.join(ROOT, name)
        for filename in ("README.md", "practice-drills.md"):
            path = os.path.join(directory, filename)
            if not os.path.exists(path):
                errors.append(f"{rel(path)}: missing")
                continue

            text = open(path, encoding="utf-8").read()
            lines = text.splitlines()
            in_fence = False
            h1 = 0
            fences = 0
            for line in lines:
                if line.lstrip().startswith("```"):
                    in_fence = not in_fence
                    fences += 1
                if not in_fence and H1_RE.match(line):
                    h1 += 1
            if h1 != 1:
                errors.append(f"{rel(path)}: expected 1 H1, found {h1}")
            if fences % 2:
                errors.append(f"{rel(path)}: unbalanced code fences ({fences})")
            for phrase in BOILERPLATE:
                if phrase in text:
                    errors.append(f"{rel(path)}: generated boilerplate: {phrase!r}")

            first = lines[0] if lines else ""
            if not first.startswith(f"# {name[:2]} —"):
                errors.append(f"{rel(path)}: title does not start with '# {name[:2]} —'")


def check_links() -> None:
    for directory, _, files in os.walk(ROOT):
        if ".git" in directory.split(os.sep):
            continue
        for filename in files:
            if not filename.endswith(".md"):
                continue
            path = os.path.join(directory, filename)
            text = open(path, encoding="utf-8").read()
            for match in LINK_RE.finditer(text):
                target = match.group(1).split("#")[0]
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = os.path.normpath(os.path.join(directory, target))
                if not os.path.exists(resolved):
                    errors.append(f"{rel(path)}: broken link -> {target}")


def check_labs() -> None:
    labs_root = os.path.join(ROOT, "labs")
    if not os.path.isdir(labs_root):
        errors.append("labs/: missing")
        return

    numbers: list[int] = []
    for name in sorted(os.listdir(labs_root)):
        path = os.path.join(labs_root, name)
        if not os.path.isdir(path) or not LAB_RE.match(name):
            continue
        numbers.append(int(name[:2]))
        if not os.path.exists(os.path.join(path, "README.md")):
            errors.append(f"{rel(path)}: missing README.md")

    if len(numbers) != len(set(numbers)):
        errors.append(f"labs/: duplicate lab numbers: {numbers}")


def main() -> int:
    check_lessons()
    check_links()
    check_labs()

    if errors:
        for error in errors:
            print(f"FAIL  {error}")
        print(f"\n{len(errors)} problem(s)")
        return 1

    print(f"OK  {len(lesson_dirs())} lessons, links, labs and fences")
    return 0


if __name__ == "__main__":
    sys.exit(main())
