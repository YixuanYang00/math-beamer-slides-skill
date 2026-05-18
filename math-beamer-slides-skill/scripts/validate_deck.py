#!/usr/bin/env python3
"""Validate common Math Beamer deck invariants.

This script is intentionally conservative. It catches deterministic issues that
are easy to miss during manual drafting; it does not replace mathematical review
or visual PDF inspection.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


ISSUE_ORDER = {"critical": 0, "major": 1, "minor": 2}
IMAGE_EXTENSIONS = (".pdf", ".png", ".jpg", ".jpeg", ".webp")
BACKGROUND_BITMAP_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp")
SECTION_NAV_LIMIT = 24
SUBSECTION_NAV_LIMIT = 18
CJK_SECTION_NAV_LIMIT = 12
CJK_SUBSECTION_NAV_LIMIT = 8
PREFERRED_SECTION_COUNT = 5
MAX_SECTION_COUNT = 7
MAX_SUBSECTIONS_PER_SECTION = 4
FULL_SEMINAR_FRAME_THRESHOLD = 30
MIN_FULL_SEMINAR_BACKGROUND_BITMAP_FRAMES = 3
PLACEHOLDER_PATTERNS = (
    re.compile(r"<[A-Za-z\u4e00-\u9fff][^<>\n]{2,120}>"),
    re.compile(r"\bReplace this\b", re.IGNORECASE),
    re.compile(r"\bTODO\b", re.IGNORECASE),
    re.compile(r"在这里替换"),
    re.compile(r"待补充|待填写|占位"),
)
CONTENT_COMMANDS = (
    "includegraphics",
    "input",
    "include",
    "titlepage",
    "tableofcontents",
)
CONTENT_ENVIRONMENTS = (
    "tikzpicture",
)
INCLUDEGRAPHICS_PATTERN = re.compile(
    r"\\includegraphics\s*(?:\[(?P<options>[^\]]*)\])?\s*\{(?P<path>[^{}]+)\}",
    flags=re.DOTALL,
)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def add_issue(
    issues: list[dict[str, str]],
    severity: str,
    check: str,
    message: str,
    fix: str = "Apply a targeted correction for this check.",
    rewrite_scope: str = "affected frame, macro, or preamble",
) -> None:
    issues.append(
        {
            "source": "script",
            "severity": severity,
            "check": check,
            "location": "see message",
            "problem": message,
            "message": message,
            "fix": fix,
            "rewrite_scope": rewrite_scope,
            "status": "open",
        }
    )


def latex_brace_args(command: str, text: str) -> list[str]:
    pattern = re.compile(r"\\" + re.escape(command) + r"\s*(?:\[[^\]]*\]\s*)?\{([^{}]+)\}")
    return pattern.findall(text)


def strip_latex_comments(text: str) -> str:
    stripped_lines = []
    for line in text.splitlines():
        index = 0
        while True:
            index = line.find("%", index)
            if index == -1:
                stripped_lines.append(line)
                break
            backslashes = 0
            cursor = index - 1
            while cursor >= 0 and line[cursor] == "\\":
                backslashes += 1
                cursor -= 1
            if backslashes % 2 == 0:
                stripped_lines.append(line[:index])
                break
            index += 1
    return "\n".join(stripped_lines)


def visible_latex_label(raw: str) -> str:
    label = re.sub(r"\$([^$]*)\$", r"\1", raw)
    label = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?", "", label)
    label = re.sub(r"[{}\\]", "", label)
    return re.sub(r"\s+", " ", label).strip()


def iter_frames(text: str) -> list[tuple[int, str, str]]:
    frame_pattern = re.compile(
        r"\\begin\{frame\}(?:\[[^\]]*\])?\s*(?:\{([^{}]*)\})?(.*?)\\end\{frame\}",
        flags=re.DOTALL,
    )
    frames: list[tuple[int, str, str]] = []
    for index, match in enumerate(frame_pattern.finditer(text), start=1):
        title = match.group(1) or ""
        body = match.group(2)
        if not title:
            title_match = re.search(r"\\frametitle(?:\[[^\]]*\])?\{([^{}]+)\}", body)
            if title_match:
                title = title_match.group(1)
        frames.append((index, visible_latex_label(title), body))
    return frames


def frame_has_meaningful_content(body: str) -> bool:
    cleaned = strip_latex_comments(body)
    cleaned = re.sub(r"\\outlineanchor\{[^{}]*\}", " ", cleaned)
    cleaned = re.sub(r"\\hypertarget\{[^{}]*\}\{[^{}]*\}", " ", cleaned)
    cleaned = re.sub(r"\\label\{[^{}]*\}", " ", cleaned)
    cleaned = re.sub(r"\\frametitle(?:\[[^\]]*\])?\{[^{}]*\}", " ", cleaned)

    command_pattern = "|".join(re.escape(command) for command in CONTENT_COMMANDS)
    if re.search(r"\\" + rf"(?:{command_pattern})\b", cleaned):
        return True

    environment_pattern = "|".join(re.escape(environment) for environment in CONTENT_ENVIRONMENTS)
    if re.search(r"\\begin\{" + rf"(?:{environment_pattern})" + r"\}", cleaned):
        return True

    cleaned = re.sub(r"\\(?:begin|end)\{[^{}]*\}", " ", cleaned)
    cleaned = re.sub(
        r"\\(?:centering|small|footnotesize|scriptsize|normalsize|large|Large|LARGE|huge|Huge)\b",
        " ",
        cleaned,
    )
    cleaned = re.sub(r"\\(?:vspace|hspace)\*?\{[^{}]*\}", " ", cleaned)
    visible = visible_latex_label(cleaned)
    return bool(re.search(r"[A-Za-z0-9\u4e00-\u9fff]", visible))


def is_background_label(label: str) -> bool:
    normalized = visible_latex_label(label).casefold()
    return any(token in normalized for token in ("background", "motivation", "背景", "动机"))


def included_graphics(text: str) -> list[str]:
    return latex_brace_args("includegraphics", text)


def is_bitmap_graphic(path: str) -> bool:
    return Path(path).suffix.casefold() in BACKGROUND_BITMAP_EXTENSIONS


def full_slide_includegraphics(text: str) -> list[tuple[str, str]]:
    matches: list[tuple[str, str]] = []
    for match in INCLUDEGRAPHICS_PATTERN.finditer(text):
        options = match.group("options") or ""
        if r"\paperwidth" in options or r"\paperheight" in options:
            matches.append((match.group("path"), re.sub(r"\s+", " ", options).strip()))
    return matches


def has_cjk(text: str) -> bool:
    return any(
        "\u4e00" <= char <= "\u9fff"
        or "\u3400" <= char <= "\u4dbf"
        or "\u3040" <= char <= "\u30ff"
        or "\uac00" <= char <= "\ud7af"
        for char in text
    )


def source_navigation_structure(text: str) -> list[dict[str, object]]:
    uncommented = strip_latex_comments(text)
    pattern = re.compile(
        r"\\(?P<kind>section|subsection)\s*(?P<star>\*)?\s*"
        r"(?:\[(?P<short>[^\]]*)\]\s*)?\{(?P<long>[^{}]+)\}"
    )

    sections: list[dict[str, object]] = []
    current_section: dict[str, object] | None = None

    for match in pattern.finditer(uncommented):
        if match.group("star"):
            continue
        kind = match.group("kind")
        short = match.group("short")
        long_title = match.group("long")
        nav_label = visible_latex_label(short if short is not None else long_title)

        if kind == "section":
            current_section = {"label": nav_label, "subsections": []}
            sections.append(current_section)
        elif current_section is not None:
            current_section["subsections"].append(nav_label)  # type: ignore[index,union-attr]

    return sections


def check_overlay_commands(text: str, issues: list[dict[str, str]]) -> None:
    for command in ("pause", "onslide", "only", "uncover"):
        if re.search(r"\\" + command + r"\b", text):
            add_issue(
                issues,
                "major",
                "no-overlays",
                f"Found \\{command}; this skill requires static slides without overlays.",
            )


def check_tiny(text: str, issues: list[dict[str, str]]) -> None:
    if re.search(r"\\tiny\b", text):
        add_issue(
            issues,
            "major",
            "no-tiny",
            "Found \\tiny; split dense slides instead of shrinking user-facing content.",
        )


def check_documentclass(text: str, issues: list[dict[str, str]]) -> None:
    match = re.search(r"\\documentclass(?:\[[^\]]*\])?\{([^{}]+)\}", text)
    if not match:
        add_issue(issues, "major", "documentclass", "No \\documentclass declaration found.")
        return

    documentclass = match.group(1)
    if documentclass not in {"beamer", "ctexbeamer"}:
        add_issue(
            issues,
            "major",
            "documentclass",
            f"Expected beamer or ctexbeamer document class, found {documentclass}.",
        )

    options_match = re.search(r"\\documentclass\[([^\]]*)\]\{" + re.escape(documentclass) + r"\}", text)
    if options_match:
        options = options_match.group(1)
        if "aspectratio=169" not in options:
            add_issue(
                issues,
                "major",
                "aspect-ratio",
                "Reference Math Beamer decks default to 16:9; include aspectratio=169 unless a supplied template requires otherwise.",
            )
        if "10pt" not in options:
            add_issue(
                issues,
                "minor",
                "font-size",
                "Reference Math Beamer decks default to 10pt unless a supplied template requires otherwise.",
            )
    else:
        add_issue(
            issues,
            "major",
            "aspect-ratio",
            "No documentclass options found; include [10pt,aspectratio=169] for the reference template.",
        )
        add_issue(
            issues,
            "minor",
            "font-size",
            "No documentclass options found; include [10pt,aspectratio=169] for the reference template.",
        )


def check_outline_links(text: str, issues: list[dict[str, str]]) -> None:
    link_targets = []
    link_targets.extend(latex_brace_args("outlineitemlink", text))
    link_targets.extend(latex_brace_args("outlinesubitemlink", text))
    anchors = latex_brace_args("outlineanchor", text)

    anchor_counts: dict[str, int] = {}
    for anchor in anchors:
        anchor_counts[anchor] = anchor_counts.get(anchor, 0) + 1

    for target in sorted(set(link_targets)):
        if target not in anchor_counts:
            add_issue(
                issues,
                "major",
                "outline-links",
                f"Outline link target '{target}' has no matching \\outlineanchor.",
            )

    for anchor, count in sorted(anchor_counts.items()):
        if count > 1:
            add_issue(
                issues,
                "major",
                "outline-links",
                f"Outline anchor '{anchor}' is defined {count} times.",
            )
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", anchor):
            add_issue(
                issues,
                "minor",
                "outline-links",
                f"Outline anchor '{anchor}' should be stable ASCII with letters, digits, and hyphens only.",
            )


def check_navigation_fit(text: str, issues: list[dict[str, str]]) -> None:
    sections = source_navigation_structure(text)

    for section in sections:
        nav_label = str(section["label"])
        limit = CJK_SECTION_NAV_LIMIT if has_cjk(nav_label) else SECTION_NAV_LIMIT
        if len(nav_label) > limit:
            add_issue(
                issues,
                "minor",
                "navigation-fit",
                f"Section navigation label '{nav_label}' is {len(nav_label)} characters; the bundled top navigation budget is about {limit}.",
                "Use a short optional title such as \\section[Short]{Long Title}, or merge/rename sections.",
                "section title or outline structure",
            )

        for subsection_label in section["subsections"]:  # type: ignore[union-attr]
            nav_label = str(subsection_label)
            limit = CJK_SUBSECTION_NAV_LIMIT if has_cjk(nav_label) else SUBSECTION_NAV_LIMIT
            if len(nav_label) > limit:
                add_issue(
                    issues,
                    "minor",
                    "navigation-fit",
                    f"Subsection navigation label '{nav_label}' is {len(nav_label)} characters; the bundled right-header budget is about {limit}.",
                    "Use a short optional title such as \\subsection[Short]{Long Topic}, or omit minor subsection navigation.",
                    "subsection title or local navigation",
                )

    if len(sections) > MAX_SECTION_COUNT:
        add_issue(
            issues,
            "major",
            "navigation-fit",
            f"Found {len(sections)} first-level sections; the bundled stacked top navigation is likely to become too tall above {MAX_SECTION_COUNT}.",
            "Group related material under fewer top-level sections and use outline transition frames or subsections for local structure.",
            "deck outline and section structure",
        )
    elif len(sections) > PREFERRED_SECTION_COUNT:
        add_issue(
            issues,
            "minor",
            "navigation-fit",
            f"Found {len(sections)} first-level sections; the preferred bundled navigation range is {PREFERRED_SECTION_COUNT} or fewer unless labels are very short.",
            "Check the compiled PDF header and merge sections if the top navigation is visually crowded.",
            "deck outline and section structure",
        )

    for section in sections:
        subsection_count = len(section["subsections"])  # type: ignore[arg-type]
        if subsection_count > MAX_SUBSECTIONS_PER_SECTION:
            add_issue(
                issues,
                "minor",
                "navigation-fit",
                f"Section '{section['label']}' has {subsection_count} subsections; the blue right-half navigation is likely to crowd above {MAX_SUBSECTIONS_PER_SECTION}.",
                "Keep only major local topics as subsections, shorten labels, or omit subsection commands for minor frames.",
                "subsection structure",
            )


def check_navigation_aux_sync(tex_path: Path, text: str, issues: list[dict[str, str]]) -> None:
    nav_path = tex_path.with_suffix(".nav")
    if not nav_path.exists():
        return

    sections = source_navigation_structure(text)
    source_section_count = len(sections)
    source_subsection_count = sum(len(section["subsections"]) for section in sections)  # type: ignore[arg-type]
    nav_text = read_text(nav_path)
    nav_section_count = len(re.findall(r"\\sectionentry\s*\{", nav_text))
    nav_subsection_count = len(re.findall(r"\\beamer@subsectionentry\s*\{", nav_text))

    if nav_section_count != source_section_count:
        add_issue(
            issues,
            "major",
            "navigation-completeness",
            f"Compiled .nav file has {nav_section_count} section entries, but the source has {source_section_count}; the top navigation can omit sections.",
            "Clean stale .aux/.nav/.snm/.toc/.out files if needed, then run XeLaTeX twice.",
            "compile artifacts and navigation",
        )

    if source_subsection_count and nav_subsection_count != source_subsection_count:
        add_issue(
            issues,
            "minor",
            "navigation-completeness",
            f"Compiled .nav file has {nav_subsection_count} subsection entries, but the source has {source_subsection_count}; local topic navigation may be stale.",
            "Run XeLaTeX twice after subsection changes; clean stale auxiliary files if the mismatch persists.",
            "compile artifacts and local navigation",
        )


def check_unresolved_placeholders(text: str, issues: list[dict[str, str]]) -> None:
    stripped = strip_latex_comments(text)
    for pattern in PLACEHOLDER_PATTERNS:
        match = pattern.search(stripped)
        if match:
            snippet = re.sub(r"\s+", " ", match.group(0)).strip()
            add_issue(
                issues,
                "major",
                "unresolved-placeholders",
                f"Found unresolved placeholder text '{snippet}'. Replace all template placeholders with deck-specific content.",
                fix="Replace placeholder text with source-specific mathematical content, or remove the frame if it is not part of the talk.",
                rewrite_scope="frame containing the placeholder",
            )
            return


def check_empty_frames(text: str, issues: list[dict[str, str]]) -> None:
    for index, title, body in iter_frames(strip_latex_comments(text)):
        if not frame_has_meaningful_content(body):
            label = f" '{title}'" if title else ""
            add_issue(
                issues,
                "major",
                "empty-frame",
                f"Frame {index}{label} has no visible content beyond anchors or formatting commands.",
                fix="Add source-specific content, a figure, a diagram, or remove the empty frame.",
                rewrite_scope="empty frame",
            )


def check_background_content(text: str, issues: list[dict[str, str]]) -> None:
    stripped = strip_latex_comments(text)
    sections = list(re.finditer(r"\\section(?:\[[^\]]*\])?\{([^{}]+)\}", stripped))

    reported_background_titles: set[str] = set()
    for section_index, section_match in enumerate(sections):
        section_title = visible_latex_label(section_match.group(1))
        if not is_background_label(section_title):
            continue

        start = section_match.end()
        end = sections[section_index + 1].start() if section_index + 1 < len(sections) else len(stripped)
        section_body = stripped[start:end]
        section_frames = iter_frames(section_body)

        if not section_frames:
            add_issue(
                issues,
                "major",
                "background-content",
                f"Background section '{section_title}' has no frames.",
                fix="Draft concrete background or motivation frames, or remove the section if the deck scope is intentionally short.",
                rewrite_scope="background section",
            )
            continue

        if not any(frame_has_meaningful_content(body) for _, _, body in section_frames):
            add_issue(
                issues,
                "major",
                "background-content",
                f"Background section '{section_title}' contains no visible content.",
                fix="Add source-specific motivation, problem context, or visual explanation before the formal setup.",
                rewrite_scope="background section",
            )

        for frame_index, frame_title, body in section_frames:
            if not frame_has_meaningful_content(body):
                reported_background_titles.add(frame_title)
                label = f" '{frame_title}'" if frame_title else ""
                add_issue(
                    issues,
                    "major",
                    "background-content",
                    f"Background frame{label} is empty.",
                    fix="Replace the empty background frame with a specific motivation, historical context, mechanism diagram, or application visual.",
                    rewrite_scope="background frame",
                )

    for _, frame_title, body in iter_frames(stripped):
        if frame_title in reported_background_titles or not is_background_label(frame_title):
            continue
        if not frame_has_meaningful_content(body):
            label = f" '{frame_title}'" if frame_title else ""
            add_issue(
                issues,
                "major",
                "background-content",
                f"Background or motivation frame{label} is empty.",
                fix="Replace the empty background frame with source-specific narrative content or remove it.",
                rewrite_scope="background frame",
            )


def check_background_bitmap_quota(text: str, issues: list[dict[str, str]]) -> None:
    stripped = strip_latex_comments(text)
    all_frames = iter_frames(stripped)
    if len(all_frames) < FULL_SEMINAR_FRAME_THRESHOLD:
        return

    sections = list(re.finditer(r"\\section(?:\[[^\]]*\])?\{([^{}]+)\}", stripped))
    background_bitmap_frames = 0
    background_graphics: list[str] = []

    for section_index, section_match in enumerate(sections):
        section_title = visible_latex_label(section_match.group(1))
        if not is_background_label(section_title):
            continue

        start = section_match.end()
        end = sections[section_index + 1].start() if section_index + 1 < len(sections) else len(stripped)
        for _, _, frame_body in iter_frames(stripped[start:end]):
            frame_graphics = included_graphics(frame_body)
            background_graphics.extend(frame_graphics)
            if any(is_bitmap_graphic(path) for path in frame_graphics):
                background_bitmap_frames += 1

    if background_bitmap_frames >= MIN_FULL_SEMINAR_BACKGROUND_BITMAP_FRAMES:
        return

    found = len([path for path in background_graphics if is_bitmap_graphic(path)])
    add_issue(
        issues,
        "major",
        "background-bitmap-quota",
        (
            f"Full seminar deck has {background_bitmap_frames} background/motivation frames with local bitmap "
            f"\\includegraphics assets; expected at least {MIN_FULL_SEMINAR_BACKGROUND_BITMAP_FRAMES}. "
            "TikZ-only diagrams do not satisfy the required downloaded/generated background image quota."
        ),
        fix=(
            "Download or generate at least 3 polished local bitmap background visuals "
            "(.png, .jpg, .jpeg, or .webp), insert them with \\includegraphics in image-forward "
            "background/motivation frames, and record source or generation notes in the manifest."
        ),
        rewrite_scope="background/motivation visual assets and frames",
    )
    if background_graphics and found == 0:
        add_issue(
            issues,
            "minor",
            "background-bitmap-quota",
            "Background/motivation frames include graphics, but none are local bitmap files that count toward the required generated/downloaded background-image quota.",
            fix="Use generated or downloaded raster assets for the required background-image quota; keep vector/TikZ diagrams only as supplements.",
            rewrite_scope="background/motivation graphics",
        )


def check_background_image_layout(text: str, issues: list[dict[str, str]]) -> None:
    stripped = strip_latex_comments(text)
    sections = list(re.finditer(r"\\section(?:\[[^\]]*\])?\{([^{}]+)\}", stripped))
    reported_titles: set[str] = set()

    def report_frame(frame_title: str, message: str) -> None:
        label = f" '{frame_title}'" if frame_title else ""
        add_issue(
            issues,
            "major",
            "background-image-layout",
            f"Background/motivation frame{label} {message}",
            fix=(
                "Use a content-area image layout such as two columns or a bounded panel "
                "with width=\\linewidth, height between .45\\textheight and .62\\textheight, "
                "and keepaspectratio. Keep the frame title, navigation, footer, and margins visible."
            ),
            rewrite_scope="background/motivation image frame",
        )

    for section_index, section_match in enumerate(sections):
        section_title = visible_latex_label(section_match.group(1))
        if not is_background_label(section_title):
            continue

        start = section_match.end()
        end = sections[section_index + 1].start() if section_index + 1 < len(sections) else len(stripped)
        section_body = stripped[start:end]

        if re.search(r"\\usebackgroundtemplate\b", section_body):
            add_issue(
                issues,
                "major",
                "background-image-layout",
                f"Background section '{section_title}' uses \\usebackgroundtemplate; background images should not fill the whole slide.",
                fix="Replace the background template with a normal content-area \\includegraphics layout.",
                rewrite_scope="background section image layout",
            )
        if re.search(r"\\begin\{frame\}\[[^\]]*\bplain\b[^\]]*\]", section_body):
            add_issue(
                issues,
                "major",
                "background-image-layout",
                f"Background section '{section_title}' uses a plain frame; background image frames should keep normal navigation and footer chrome.",
                fix="Use a normal frame for background or motivation image slides and keep images inside the content area.",
                rewrite_scope="background section frame options",
            )

        for _, frame_title, frame_body in iter_frames(section_body):
            for path, options in full_slide_includegraphics(frame_body):
                reported_titles.add(frame_title)
                report_frame(
                    frame_title,
                    f"uses full-slide image sizing for '{path}' with options [{options}].",
                )

    for _, frame_title, frame_body in iter_frames(stripped):
        if frame_title in reported_titles or not is_background_label(frame_title):
            continue
        if re.search(r"\\usebackgroundtemplate\b", frame_body):
            report_frame(frame_title, "uses \\usebackgroundtemplate, which can make the image fill the slide.")
        for path, options in full_slide_includegraphics(frame_body):
            report_frame(
                frame_title,
                f"uses full-slide image sizing for '{path}' with options [{options}].",
            )


def check_graphics_paths(tex_path: Path, text: str, issues: list[dict[str, str]]) -> None:
    graphics = latex_brace_args("includegraphics", text)
    if not graphics:
        return

    root = tex_path.parent
    for raw_path in graphics:
        if "\\" in raw_path or "{" in raw_path or "}" in raw_path:
            continue
        candidate = (root / raw_path).resolve()
        if candidate.suffix:
            exists = candidate.exists()
        else:
            exists = any(candidate.with_suffix(ext).exists() for ext in IMAGE_EXTENSIONS)
        if not exists:
            add_issue(
                issues,
                "critical",
                "graphics",
                f"Included graphic '{raw_path}' was not found relative to {root}.",
            )

    manifest_candidates = [
        root / "figures" / "source-notes.md",
        root / "figures" / "image-source-manifest.md",
        root / "image-source-manifest.md",
        root / "deck-manifest.md",
    ]
    if not any(path.exists() for path in manifest_candidates):
        add_issue(
            issues,
            "minor",
            "image-manifest",
            "Graphics are included but no local image source manifest or deck manifest was found.",
        )


def check_frame_density(text: str, issues: list[dict[str, str]]) -> None:
    frames = re.findall(r"\\begin\{frame\}.*?\\end\{frame\}", text, flags=re.DOTALL)
    for index, frame in enumerate(frames, start=1):
        display_math = len(re.findall(r"\\\[(.*?)\\\]", frame, flags=re.DOTALL))
        display_math += len(re.findall(r"\\begin\{(?:equation|align|align\*|gather|gather\*)\}", frame))
        if display_math > 2:
            add_issue(
                issues,
                "minor",
                "frame-density",
                f"Frame {index} has {display_math} displayed math environments; the skill limit is 2.",
            )

        item_count = len(re.findall(r"(^|[^\\])\\item\b", frame))
        if item_count > 7:
            add_issue(
                issues,
                "minor",
                "frame-density",
                f"Frame {index} has {item_count} bullet items; the skill limit is 7.",
            )


def run_checks(tex_path: Path) -> dict[str, object]:
    text = read_text(tex_path)
    issues: list[dict[str, str]] = []

    check_overlay_commands(text, issues)
    check_tiny(text, issues)
    check_documentclass(text, issues)
    check_unresolved_placeholders(text, issues)
    check_empty_frames(text, issues)
    check_background_content(text, issues)
    check_background_bitmap_quota(text, issues)
    check_background_image_layout(text, issues)
    check_outline_links(text, issues)
    check_navigation_fit(text, issues)
    check_navigation_aux_sync(tex_path, text, issues)
    check_graphics_paths(tex_path, text, issues)
    check_frame_density(text, issues)

    issues.sort(key=lambda issue: (ISSUE_ORDER[issue["severity"]], issue["check"], issue["message"]))
    return {
        "file": str(tex_path),
        "issue_count": len(issues),
        "issues": issues,
    }


def print_text_report(result: dict[str, object]) -> None:
    print(f"Validated: {result['file']}")
    print(f"Issues: {result['issue_count']}")
    for issue in result["issues"]:
        print(f"[{issue['severity'].upper()}] {issue['check']}: {issue['message']}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Math Beamer deck invariants.")
    parser.add_argument("tex_file", type=Path, help="Path to a Beamer .tex file")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()

    if not args.tex_file.exists():
        print(f"error: file not found: {args.tex_file}", file=sys.stderr)
        return 2

    result = run_checks(args.tex_file.resolve())
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_text_report(result)

    severities = {issue["severity"] for issue in result["issues"]}
    return 1 if severities & {"critical", "major"} else 0


if __name__ == "__main__":
    raise SystemExit(main())
