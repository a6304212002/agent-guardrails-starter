#!/usr/bin/env python3
"""Zero-dependency pre-commit guardrail checker for the MIT starter pack.

Python 3.9+ standard library only.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from typing import List, Optional, Sequence, Tuple

REQUIRED_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    os.path.join(".github", "copilot-instructions.md"),
    os.path.join(".cursor", "rules", "core-safety.mdc"),
)

LOCKED_BASENAMES = {
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "poetry.lock",
    "AGENTS.md",
    "CLAUDE.md",
}

SECRET_PATTERNS = (
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bghp_[A-Za-z0-9]{36}\b"),
    re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(
        r"""(?i)\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|client[_-]?secret)\b\s*[:=]\s*['\"][^'\"]{12,}['\"]"""
    ),
)


def normalize_path(path: str) -> str:
    path = path.strip().replace("\\", "/")
    if path.startswith("a/") or path.startswith("b/"):
        path = path[2:]
    return path


def is_locked_path(path: str) -> bool:
    path = normalize_path(path)
    base = path.rsplit("/", 1)[-1]
    if base in LOCKED_BASENAMES or base.startswith(".env"):
        return True
    lowered = "/" + path.lower()
    return "/.github/workflows/" in lowered or path.lower().startswith(".github/workflows/")


def parse_changed_paths_and_added_lines(diff_text: str) -> Tuple[List[str], List[Tuple[str, int, str]]]:
    paths: List[str] = []
    added: List[Tuple[str, int, str]] = []
    current = ""
    new_lineno = 0
    in_hunk = False
    for raw in diff_text.splitlines():
        line = raw.rstrip("\n")
        if line.startswith("diff --git "):
            in_hunk = False
            match = re.match(r"diff --git a/(.+) b/(.+)$", line)
            if match:
                current = normalize_path(match.group(2))
                paths.append(current)
            continue
        if line.startswith("+++ "):
            new = line[4:].strip()
            if new != "/dev/null":
                current = normalize_path(new)
                if current not in paths:
                    paths.append(current)
            continue
        if line.startswith("--- "):
            old = line[4:].strip()
            if old != "/dev/null":
                old_path = normalize_path(old)
                if old_path not in paths:
                    paths.append(old_path)
            continue
        if line.startswith("@@"):
            in_hunk = True
            match = re.search(r"\+(\d+)", line)
            new_lineno = int(match.group(1)) if match else 0
            continue
        if not in_hunk:
            continue
        if line.startswith("+"):
            added.append((current, new_lineno, line[1:]))
            new_lineno += 1
        elif line.startswith("-"):
            continue
        elif line.startswith("\\"):
            continue
        else:
            new_lineno += 1
    return paths, added


def load_diff(diff_file: Optional[str], staged: bool) -> str:
    if diff_file:
        if diff_file == "-":
            return sys.stdin.read()
        with open(diff_file, "r", encoding="utf-8") as handle:
            return handle.read()
    if staged or os.path.isdir(".git") or os.path.isfile(".git"):
        proc = subprocess.run(
            ["git", "diff", "--cached", "--no-color", "--no-ext-diff"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr.strip() or "git diff failed")
        return proc.stdout
    return ""


def check_required_files(repo_dir: str) -> List[str]:
    missing = []
    for rel in REQUIRED_FILES:
        if not os.path.isfile(os.path.join(repo_dir, rel)):
            missing.append(rel.replace("\\", "/"))
    return missing


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="MIT starter guardrail pre-commit check")
    parser.add_argument("--repo-dir", default=".", help="Repository root to inspect")
    parser.add_argument("--diff-file", help="Unified diff to scan instead of the git index")
    parser.add_argument("--staged", action="store_true", help="Scan git staged changes")
    parser.add_argument("--skip-setup", action="store_true", help="Skip required-file checks")
    args = parser.parse_args(argv)

    repo_dir = os.path.abspath(args.repo_dir)
    errors: List[str] = []

    if not args.skip_setup:
        missing = check_required_files(repo_dir)
        for item in missing:
            errors.append("missing required guardrail file: %s" % item)

    try:
        diff_text = load_diff(args.diff_file, args.staged)
    except (OSError, RuntimeError) as exc:
        sys.stderr.write(str(exc) + "\n")
        return 2

    paths, added = parse_changed_paths_and_added_lines(diff_text)
    for path in paths:
        if is_locked_path(path):
            errors.append("locked path modified: %s" % path)
    for path, lineno, text in added:
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append("possible secret in %s:%s: %s" % (path, lineno, text.strip()[:160]))
                break

    if errors:
        sys.stdout.write("GUARDRAIL CHECK FAILED\n")
        for item in errors:
            sys.stdout.write("- %s\n" % item)
        return 1

    sys.stdout.write("GUARDRAIL CHECK PASSED\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
