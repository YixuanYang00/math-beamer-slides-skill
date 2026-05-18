#!/usr/bin/env python3
"""Summarize LaTeX log diagnostics for Math Beamer decks."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


PATTERNS = {
    "undefined_control_sequence": re.compile(r"^! Undefined control sequence\.", re.MULTILINE),
    "latex_error": re.compile(r"^! LaTeX Error: .*$", re.MULTILINE),
    "missing_graphics": re.compile(r"(?:File `([^']+)' not found|LaTeX Error: File `([^']+)' not found)"),
    "undefined_references": re.compile(r"(?:Reference .* undefined|There were undefined references)"),
    "undefined_citations": re.compile(r"(?:Citation .* undefined|There were undefined citations)"),
    "duplicate_destinations": re.compile(
        r"(?:duplicate|already used).*destination|destination.*(?:duplicate|already used)",
        re.IGNORECASE,
    ),
    "overfull_hbox": re.compile(r"Overfull \\hbox"),
    "overfull_vbox": re.compile(r"Overfull \\vbox"),
    "missing_character": re.compile(r"Missing character: There is no .+ in font"),
}

ISSUE_TEMPLATES = {
    "undefined_control_sequence": {
        "severity": "critical",
        "problem": "LaTeX encountered an undefined control sequence.",
        "fix": "Define the missing macro, load the required package, or correct the command name.",
        "rewrite_scope": "preamble or affected frame",
    },
    "latex_error": {
        "severity": "critical",
        "problem": "LaTeX reported a blocking error.",
        "fix": "Fix the specific LaTeX syntax, package, environment, or argument error shown in the log.",
        "rewrite_scope": "affected line or environment",
    },
    "missing_graphics": {
        "severity": "critical",
        "problem": "A referenced graphics file is missing.",
        "fix": "Add the local image file, correct the include path, or remove the includegraphics command.",
        "rewrite_scope": "affected includegraphics command or asset path",
    },
    "undefined_references": {
        "severity": "major",
        "problem": "The final compile log contains undefined references.",
        "fix": "Add the missing labels or rerun the compile cycle until references resolve.",
        "rewrite_scope": "affected labels or references",
    },
    "undefined_citations": {
        "severity": "major",
        "problem": "The final compile log contains undefined citations.",
        "fix": "Add the missing bibliography entry, correct the citation key, or run the bibliography step.",
        "rewrite_scope": "bibliography entry or citation command",
    },
    "duplicate_destinations": {
        "severity": "major",
        "problem": "The PDF has duplicate hyperlink destinations.",
        "fix": "Rename duplicate anchors or labels to unique stable ASCII identifiers.",
        "rewrite_scope": "affected anchor or label",
    },
    "overfull_hbox": {
        "severity": "minor",
        "problem": "The log reports overfull horizontal boxes.",
        "fix": "Split dense text or formulas, shorten labels, or move material to another frame.",
        "rewrite_scope": "affected frame",
    },
    "overfull_vbox": {
        "severity": "minor",
        "problem": "The log reports overfull vertical boxes.",
        "fix": "Split the frame, reduce nonessential content, or move details to backup slides.",
        "rewrite_scope": "affected frame",
    },
    "missing_character": {
        "severity": "major",
        "problem": "The selected font is missing one or more glyphs.",
        "fix": "Switch to a font or Chinese-capable setup that contains the required glyphs.",
        "rewrite_scope": "font setup or affected text",
    },
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def collect_context(pattern: re.Pattern[str], text: str, limit: int = 5) -> list[str]:
    lines = text.splitlines()
    contexts: list[str] = []
    for index, line in enumerate(lines):
        if pattern.search(line):
            start = max(0, index - 1)
            end = min(len(lines), index + 3)
            snippet = "\n".join(lines[start:end]).strip()
            contexts.append(snippet)
            if len(contexts) >= limit:
                break
    return contexts


def summarize(log_path: Path) -> dict[str, object]:
    text = read_text(log_path)
    counts = {name: len(pattern.findall(text)) for name, pattern in PATTERNS.items()}
    contexts = {
        name: collect_context(pattern, text)
        for name, pattern in PATTERNS.items()
        if counts[name] and name not in {"overfull_hbox", "overfull_vbox"}
    }

    pages = None
    match = re.search(r"\((\d+) pages?[\),.]", text)
    if match:
        pages = int(match.group(1))

    fatal = any(
        counts[name] > 0
        for name in (
            "undefined_control_sequence",
            "latex_error",
            "missing_graphics",
        )
    )
    warnings = sum(
        counts[name]
        for name in (
            "undefined_references",
            "undefined_citations",
            "duplicate_destinations",
            "overfull_hbox",
            "overfull_vbox",
            "missing_character",
        )
    )

    issues = []
    for name, count in counts.items():
        if not count:
            continue
        template = ISSUE_TEMPLATES[name]
        issues.append(
            {
                "source": "compile-log",
                "severity": template["severity"],
                "check": name,
                "location": str(log_path),
                "problem": f"{template['problem']} Count: {count}.",
                "fix": template["fix"],
                "rewrite_scope": template["rewrite_scope"],
                "status": "open",
            }
        )

    return {
        "file": str(log_path),
        "pages": pages,
        "fatal": fatal,
        "warning_count": warnings,
        "counts": counts,
        "contexts": contexts,
        "issues": issues,
    }


def print_text_report(result: dict[str, object]) -> None:
    print(f"Log: {result['file']}")
    print(f"Pages: {result['pages'] if result['pages'] is not None else 'unknown'}")
    print(f"Fatal diagnostics: {'yes' if result['fatal'] else 'no'}")
    print(f"Warning count: {result['warning_count']}")
    print("Counts:")
    for key, value in result["counts"].items():
        print(f"  {key}: {value}")
    if result["issues"]:
        print("Issues:")
        for index, issue in enumerate(result["issues"], start=1):
            print(
                f"  L{index} [{issue['severity'].upper()}] {issue['check']}: "
                f"{issue['problem']} Fix: {issue['fix']} Scope: {issue['rewrite_scope']}"
            )
    if result["contexts"]:
        print("Contexts:")
        for key, snippets in result["contexts"].items():
            print(f"  {key}:")
            for snippet in snippets:
                print("    " + snippet.replace("\n", "\n    "))


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize LaTeX log diagnostics.")
    parser.add_argument("log_file", type=Path, help="Path to a .log file")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()

    if not args.log_file.exists():
        print(f"error: file not found: {args.log_file}", file=sys.stderr)
        return 2

    result = summarize(args.log_file.resolve())
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_text_report(result)
    return 1 if result["fatal"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
