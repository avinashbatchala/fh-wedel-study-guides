#!/usr/bin/env python3
"""Build the public study-guide site from the Obsidian vault.

The vault is the source of truth. This script copies only the notes that are
reachable from each course's ``Exam Prep.md``, rewrites Obsidian syntax to
Markdown understood by MkDocs Material, copies the referenced images, and
writes the navigation.

Usage:
    python3 tools/build_site.py --source "../WS26" --out docs
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote


COURSES = [
    {
        "slug": "artificial-intelligence",
        "title": "Artificial Intelligence",
        "dir": "Artificial Intelligence",
        "exam": "09 Feb 2026 · 16:00",
        "blurb": "Symbolic and algorithmic AI, machine learning, computer vision and deep learning.",
    },
    {
        "slug": "medical-engineering",
        "title": "Medical Engineering",
        "dir": "Medical Engineering",
        "exam": "04 Feb 2026 · 16:00",
        "blurb": "Medical informatics, hospital systems, DRG, imaging physics and image processing.",
    },
    {
        "slug": "distributed-systems",
        "title": "Distributed Systems",
        "dir": "Distributed Systems",
        "exam": "12 Feb 2026 · 13:00",
        "blurb": "Transparency, threads, RPC and serialization, Erlang, clocks and coordination.",
    },
]

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}

FENCE_RE = re.compile(r"^(`{3,}|~{3,})[^\n]*\n.*?^\1[^\n]*(?:\n|$)", re.MULTILINE | re.DOTALL)
WIKILINK_RE = re.compile(r"(!?)\[\[([^\]]+)\]\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
BLOCK_ID_RE = re.compile(r"\s+\^([A-Za-z0-9_-]+)\s*$")
CALLOUT_RE = re.compile(r"^>\s*\[!([A-Za-z]+)\][+-]?\s*(.*)$")
SCOPE_RE = re.compile(r"^>\s*\*\*Scope:\*\*\s*(.+)$", re.MULTILINE)


@dataclass
class Note:
    stem: str
    path: Path
    slug: str
    title: str
    text: str
    headings: dict[str, str] = field(default_factory=dict)
    block_ids: set[str] = field(default_factory=set)
    scope: str = ""


@dataclass
class Course:
    config: dict
    notes: dict[str, Note] = field(default_factory=dict)
    image_names: set[str] = field(default_factory=set)


def slugify(value: str) -> str:
    """Return a stable, URL-safe slug for a filename or heading."""
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def clean_heading(value: str) -> str:
    """Remove the Markdown decoration that should not influence an anchor."""
    value = re.sub(r"[*_`~]", "", value)
    value = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", value)
    return value.replace("&amp;", "&")


def normalize_heading(value: str) -> str:
    value = clean_heading(value)
    value = value.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", value).strip().lower()


def split_code(text: str) -> list[tuple[bool, str]]:
    """Split text into (is_code, chunk) pairs so fenced code stays untouched."""
    chunks: list[tuple[bool, str]] = []
    position = 0
    for match in FENCE_RE.finditer(text):
        if match.start() > position:
            chunks.append((False, text[position : match.start()]))
        chunks.append((True, match.group(0)))
        position = match.end()
    if position < len(text):
        chunks.append((False, text[position:]))
    return chunks


def split_inline_code(text: str) -> list[tuple[bool, str]]:
    """Split text into (is_code, chunk) pairs for single-line inline code."""
    chunks: list[tuple[bool, str]] = []
    position = 0
    for match in re.finditer(r"`+[^`]*`+", text):
        if match.start() > position:
            chunks.append((False, text[position : match.start()]))
        chunks.append((True, match.group(0)))
        position = match.end()
    if position < len(text):
        chunks.append((False, text[position:]))
    return chunks


def parse_note(path: Path, slug: str) -> Note:
    text = path.read_text(encoding="utf-8")
    note = Note(stem=path.stem, path=path, slug=slug, title=path.stem, text=text)

    for is_code, chunk in split_code(text):
        if is_code:
            continue
        for line in chunk.splitlines():
            heading = HEADING_RE.match(line)
            if heading:
                raw = heading.group(2).rstrip("#").strip()
                anchor = slugify(clean_heading(raw))
                note.headings[raw] = anchor
                note.headings[normalize_heading(raw)] = anchor
            block = BLOCK_ID_RE.search(line)
            if block:
                note.block_ids.add(block.group(1))

    scope = SCOPE_RE.search(text)
    if scope:
        note.scope = scope.group(1).strip()
    return note


def map_callout(kind: str) -> str:
    return {
        "info": "info",
        "tip": "tip",
        "important": "warning",
        "warning": "warning",
        "note": "note",
        "success": "success",
        "question": "question",
        "danger": "danger",
        "example": "example",
        "quote": "quote",
    }.get(kind.lower(), "note")


def convert_callouts(text: str) -> str:
    lines = text.split("\n")
    out: list[str] = []
    index = 0
    while index < len(lines):
        match = CALLOUT_RE.match(lines[index])
        if not match:
            out.append(lines[index])
            index += 1
            continue

        kind = map_callout(match.group(1))
        title = match.group(2).strip().replace('"', "'")
        out.append(f'!!! {kind} "{title}"' if title else f"!!! {kind}")
        index += 1
        while index < len(lines) and lines[index].startswith(">"):
            content = re.sub(r"^>\s?", "", lines[index])
            out.append(f"    {content}" if content else "")
            index += 1
    return "\n".join(out)


def normalize_blockquotes(text: str) -> str:
    """Give the chapter-intro meta lines their own paragraph."""
    out: list[str] = []
    for line in text.split("\n"):
        if re.match(r"^>\s*\*\*(Sources|Exam weight|Note|Hard fact):\*\*", line) and out:
            previous = out[-1].strip()
            if previous.startswith(">") and previous != ">":
                out.append(">")
        out.append(line)
    return "\n".join(out)


def normalize_display_math(text: str) -> str:
    """Put blank lines around `$$...$$` blocks.

    Arithmatex only treats `$$...$$` as display math when it is its own
    Markdown block. Inside a blockquote the separator must be a `>` line.
    """
    lines = text.split("\n")
    out: list[str] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        prefix_match = re.match(r"^(\s*>\s*|\s*)(.*)$", line)
        prefix = prefix_match.group(1)
        content = prefix_match.group(2)

        if not content.startswith("$$"):
            out.append(line)
            index += 1
            continue

        block: list[str] = []
        while index < len(lines):
            current = lines[index]
            block.append(current)
            body = re.match(r"^(\s*>\s*|\s*)(.*)$", current).group(2)
            index += 1
            if len(body) >= 4 and body.endswith("$$"):
                break

        blank = prefix.rstrip()
        if out and out[-1].strip() not in ("", ">"):
            out.append(blank)
        out.extend(block)
        if index < len(lines) and lines[index].strip() not in ("", ">"):
            out.append(blank)

    return "\n".join(out)


def convert_anchors(text: str) -> str:
    """Insert explicit anchors for headings and Obsidian block IDs."""
    out: list[str] = []
    for line in text.split("\n"):
        heading = HEADING_RE.match(line)
        block = BLOCK_ID_RE.search(line)

        if heading:
            raw = heading.group(2).rstrip("#").strip()
            out.append(f'<a id="{slugify(clean_heading(raw))}"></a>')
            # Keep the table of contents readable: it does not run MathJax.
            line = re.sub(r"\$([^$]+)\$", r"\1", line)

        if block:
            out.append(f'<a id="{block.group(1)}"></a>')
            line = BLOCK_ID_RE.sub("", line).rstrip()

        out.append(line)
    return "\n".join(out)


class LinkResolver:
    def __init__(self, course: Course):
        self.course = course

    def resolve(self, target: str, current: Note) -> tuple[str, str] | None:
        """Return (href, display text) for an Obsidian link target."""
        if "|" in target:
            target, alias = target.split("|", 1)
        else:
            alias = None
        target = target.strip()

        if target.startswith("#"):
            note_name = current.stem
            anchor_part = target[1:]
        else:
            note_name, _, anchor_part = target.partition("#")
            note_name = note_name.strip()
            anchor_part = anchor_part.strip()

        if note_name in ("", current.stem):
            note = current
            href_prefix = ""
        elif note_name == "Exam Schedule":
            return "../exam-schedule.md", alias or "Exam Schedule"
        elif note_name == "Exam Prep":
            note = self.course.notes["Exam Prep"]
            href_prefix = "exam-prep.md"
        elif note_name in self.course.notes:
            note = self.course.notes[note_name]
            href_prefix = f"{note.slug}.md"
        else:
            return None

        if not anchor_part:
            display = alias or (note.title if note_name else current.title)
            return href_prefix or f"{note.slug}.md", display

        if anchor_part.startswith("^"):
            anchor = anchor_part[1:]
        else:
            anchor = note.headings.get(anchor_part) or note.headings.get(normalize_heading(anchor_part))
            if anchor is None:
                print(
                    f"  ! unresolved heading: {current.path.name} -> {note_name or current.stem}#{anchor_part}",
                    file=sys.stderr,
                )
                anchor = slugify(clean_heading(anchor_part))

        display = alias
        if display is None:
            display = anchor_part.lstrip("^") if anchor_part.startswith("^") else anchor_part

        if note is current:
            return f"#{anchor}", display
        return f"{href_prefix}#{anchor}", display

    def convert(self, text: str, current: Note) -> str:
        def replace(match: re.Match) -> str:
            embed, body = match.group(1), match.group(2)
            target = body.split("|", 1)[0].strip()

            if embed:
                image = self.course.notes[current.stem].path.parent / "attachments" / target
                if image.suffix.lower() in IMAGE_EXTENSIONS and image.exists():
                    self.course.image_names.add(target)
                    return f"![{target}](attachments/{quote(target)})"
                print(f"  ! missing image: {current.path.name} -> {target}", file=sys.stderr)
                return target

            resolved = self.resolve(body, current)
            if resolved is None:
                print(f"  ! unresolved link: {current.path.name} -> {body}", file=sys.stderr)
                return body.split("|", 1)[-1] if "|" in body else body
            href, display = resolved
            return f"[{display}]({href})"

        pieces = split_inline_code(text)
        return "".join(
            chunk if is_code else WIKILINK_RE.sub(replace, chunk) for is_code, chunk in pieces
        )

    def transform(self, note: Note) -> str:
        chunks = []
        for is_code, chunk in split_code(note.text):
            if is_code:
                chunks.append(chunk)
                continue
            chunk = normalize_blockquotes(chunk)
            chunk = normalize_display_math(chunk)
            chunk = convert_callouts(chunk)
            chunk = convert_anchors(chunk)
            chunk = self.convert(chunk, note)
            chunks.append(chunk)
        return "".join(chunks)


def reachable_notes(course: Course) -> list[str]:
    """Follow wikilinks from Exam Prep and return the reachable note stems."""
    queue = ["Exam Prep"]
    seen: set[str] = set()
    while queue:
        stem = queue.pop(0)
        if stem in seen or stem not in course.notes:
            continue
        seen.add(stem)
        note = course.notes[stem]
        for match in WIKILINK_RE.finditer(note.text):
            body = match.group(2)
            target = body.split("|", 1)[0].split("#", 1)[0].strip()
            if target and target in course.notes and target not in seen:
                queue.append(target)
    return sorted(seen, key=lambda name: (name != "Exam Prep", name))


def build_course(source: Path, config: dict, out: Path) -> Course:
    course_dir = source / config["dir"]
    if not course_dir.is_dir():
        raise SystemExit(f"missing course directory: {course_dir}")

    course = Course(config=config)
    for path in sorted(course_dir.glob("*.md")):
        if path.name.startswith("Prompt Pack"):
            continue
        slug = "exam-prep" if path.stem == "Exam Prep" else slugify(path.stem)
        course.notes[path.stem] = parse_note(path, slug)

    names = reachable_notes(course)
    resolver = LinkResolver(course)
    target = out / config["slug"]
    target.mkdir(parents=True, exist_ok=True)

    for name in names:
        note = course.notes[name]
        converted = resolver.transform(note)
        (target / f"{note.slug}.md").write_text(converted, encoding="utf-8")

    attachments = target / "attachments"
    if course.image_names:
        attachments.mkdir(exist_ok=True)
        for image in sorted(course.image_names):
            shutil.copy2(course_dir / "attachments" / image, attachments / image)

    write_course_index(course, names, target)
    return course


def write_course_index(course: Course, names: list[str], target: Path) -> None:
    config = course.config
    chapters = [name for name in names if name != "Exam Prep"]

    lines = [
        "---",
        f"title: {config['title']}",
        "---",
        "",
        f"# {config['title']}",
        "",
        f"**Exam:** {config['exam']}",
        "",
        config["blurb"],
        "",
        f"Start with the **[Exam Prep](exam-prep.md)**. It maps every exam topic to the",
        "chapter section that teaches it and to the question-bank entries that drill it.",
        "",
        "## Chapters",
        "",
    ]
    for name in chapters:
        note = course.notes[name]
        scope = note.scope
        if scope:
            scope = re.sub(r"\s+", " ", scope)
            if len(scope) > 180:
                scope = scope[:177].rsplit(" ", 1)[0] + "…"
            lines.append(f"- **[{name}]({note.slug}.md)** — {scope}")
        else:
            lines.append(f"- **[{name}]({note.slug}.md)**")
    lines.append("")
    (target / "index.md").write_text("\n".join(lines), encoding="utf-8")


def write_site_index(out: Path, courses: list[Course]) -> None:
    lines = [
        "---",
        "title: Home",
        "---",
        "",
        "# FH Wedel Study Guides",
        "",
        "Exam prep, chapter guides and question banks for the WS 2026 semester.",
        "Each course starts from an **Exam Prep** page that maps the exam topics to the",
        "sections that teach them and to the questions that drill them.",
        "",
        '!!! note "What is here"',
        "    These are the distilled study notes. Lecture slides, exercise PDFs and other",
        "    source material are not redistributed in this repository.",
        "",
        "## Courses",
        "",
        "| Course | Exam | Start here |",
        "| --- | --- | --- |",
    ]
    for course in courses:
        config = course.config
        lines.append(
            f"| [{config['title']}]({config['slug']}/index.md) | {config['exam']} "
            f"| [Exam Prep]({config['slug']}/exam-prep.md) |"
        )
    lines += [
        "",
        "## Exam schedule",
        "",
        "| Date | Time | Course |",
        "| --- | --- | --- |",
    ]
    for course in sorted(courses, key=lambda item: item.config["exam"]):
        config = course.config
        date, time = config["exam"].split(" · ")
        lines.append(f"| {date} | {time} | [{config['title']}]({config['slug']}/index.md) |")
    lines += [
        "",
        "See the full [exam schedule](exam-schedule.md) for the semester.",
        "",
        '!!! warning "Student-made notes"',
        "    These guides are not official FH Wedel material. They were written from the",
        "    lecture slides and past papers, and they mark derived answers as derived.",
        "    Always check anything exam-critical against the official material.",
        "",
    ]
    (out / "index.md").write_text("\n".join(lines), encoding="utf-8")


def write_about(out: Path) -> None:
    (out / "about.md").write_text(
        """---
title: About
---

# About these guides

These are student-made study guides for the WS 2026 semester at FH Wedel.
They were written from the lecture slides, exercise sheets and past exam papers,
then condensed into three things per course:

- an **Exam Prep** page that ranks topics by exam value and links to the exact
  section that teaches each one,
- **chapter guides** with definitions, worked examples, comparison tables and
  traps,
- a **question bank** with the past-paper questions and worked answers.

## What is not included

Lecture slides, exercise PDFs, handouts and lab projects are **not**
redistributed here. The notes cite them by filename so you can find them in the
course material. Where a fact is derived rather than taken from an official
solution, the note says so.

## Accuracy

There is no official solution key for every course. In particular:

- **Medical Engineering** has one test exam and lecturer solutions for the
  exercises; there is no past final.
- **Distributed Systems** has three past papers but no official solutions.
- **Artificial Intelligence** has marked papers for some years, but task
  numbers differ between language versions.

Treat every answer as a study aid, not as an official key, and check anything
exam-critical against the course material.

## Reusing and correcting

The content is shared under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/):
you may reuse and adapt it for non-commercial study with attribution and the
same license. Exam questions and quoted slide material remain the property of
their respective owners.

Spotted an error? Open an issue or a pull request on
[GitHub](https://github.com/avinashbatchala/fh-wedel-study-guides).
""",
        encoding="utf-8",
    )


def write_exam_schedule(out: Path, courses: list[Course]) -> None:
    lines = [
        "---",
        "title: Exam Schedule",
        "---",
        "",
        "# Exam Schedule — WS26",
        "",
        "The published courses and their exam slots:",
        "",
        "| Date | Time | Course |",
        "| --- | --- | --- |",
    ]
    for course in sorted(courses, key=lambda item: item.config["exam"]):
        config = course.config
        date, time = config["exam"].split(" · ")
        lines.append(f"| {date} | {time} | [{config['title']}]({config['slug']}/index.md) |")
    lines += [
        "",
        "Only courses with published guides are listed. More courses will be added as",
        "their guides are finished.",
        "",
    ]
    (out / "exam-schedule.md").write_text("\n".join(lines), encoding="utf-8")


def write_mkdocs(out: Path, courses: list[Course]) -> None:
    nav = ["  - Home: index.md", "  - Exam Schedule: exam-schedule.md", "  - About: about.md"]
    for course in courses:
        config = course.config
        nav.append(f"  - {config['title']}:")
        nav.append(f"      - Overview: {config['slug']}/index.md")
        nav.append(f"      - Exam Prep: {config['slug']}/exam-prep.md")
        for name in sorted(course.notes):
            if name == "Exam Prep":
                continue
            note = course.notes[name]
            nav.append(f"      - {name}: {config['slug']}/{note.slug}.md")

    config = "\n".join(
        [
            "site_name: FH Wedel Study Guides",
            "site_description: Exam prep, chapter guides and question banks for FH Wedel courses.",
            "site_url: https://avinashbatchala.github.io/fh-wedel-study-guides/",
            "repo_url: https://github.com/avinashbatchala/fh-wedel-study-guides",
            "repo_name: avinashbatchala/fh-wedel-study-guides",
            "edit_uri: edit/main/docs/",
            "",
            "theme:",
            "  name: material",
            "  language: en",
            "  features:",
            "    - navigation.tracking",
            "    - navigation.indexes",
            "    - navigation.top",
            "    - search.suggest",
            "    - search.highlight",
            "    - content.code.copy",
            "    - toc.follow",
            "  palette:",
            '    - media: "(prefers-color-scheme: light)"',
            "      scheme: default",
            "      primary: indigo",
            "      accent: indigo",
            "      toggle:",
            "        icon: material/weather-night",
            "        name: Switch to dark mode",
            '    - media: "(prefers-color-scheme: dark)"',
            "      scheme: slate",
            "      primary: indigo",
            "      accent: indigo",
            "      toggle:",
            "        icon: material/weather-sunny",
            "        name: Switch to light mode",
            "  font:",
            "    text: Inter",
            "    code: JetBrains Mono",
            "  icon:",
            "    repo: fontawesome/brands/github",
            "",
            "markdown_extensions:",
            "  - meta",
            "  - admonition",
            "  - attr_list",
            "  - md_in_html",
            "  - tables",
            "  - footnotes",
            "  - toc:",
            "      permalink: true",
            "      toc_depth: 3",
            "  - pymdownx.details",
            "  - pymdownx.superfences",
            "  - pymdownx.highlight:",
            "      anchor_linenums: true",
            "  - pymdownx.inlinehilite",
            "  - pymdownx.tasklist:",
            "      custom_checkbox: true",
            "  - pymdownx.arithmatex:",
            "      generic: true",
            "  - pymdownx.tabbed:",
            "      alternate_style: true",
            "",
            "plugins:",
            "  - search",
            "",
            "extra_javascript:",
            "  - javascripts/mathjax.js",
            "  - https://unpkg.com/mathjax@3/es5/tex-mml-chtml.js",
            "",
            "extra_css:",
            "  - stylesheets/extra.css",
            "",
            "nav:",
            *nav,
            "",
        ]
    )
    (out.parent / "mkdocs.yml").write_text(config, encoding="utf-8")


def write_assets(out: Path) -> None:
    javascripts = out / "javascripts"
    javascripts.mkdir(exist_ok=True)
    (javascripts / "mathjax.js").write_text(
        """window.MathJax = {
  tex: {
    inlineMath: [["\\\\(", "\\\\)"]],
    displayMath: [["\\\\[", "\\\\]"]],
    processEscapes: true,
    processEnvironments: true
  },
  options: {
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex"
  }
};

document$.subscribe(() => {
  MathJax.typesetPromise();
});
""",
        encoding="utf-8",
    )

    stylesheets = out / "stylesheets"
    stylesheets.mkdir(exist_ok=True)
    (stylesheets / "extra.css").write_text(
        """.md-typeset img {
  border-radius: 0.3rem;
  max-width: 100%;
}

.md-typeset table:not([class]) {
  font-size: 0.78rem;
}

.md-typeset .admonition,
.md-typeset details {
  font-size: 0.76rem;
}
""",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="../WS26", help="path to the Obsidian vault (WS26)")
    parser.add_argument("--out", default="docs", help="output directory for the site content")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    source = (root / args.source).resolve()
    out = (root / args.out).resolve()

    if not source.is_dir():
        raise SystemExit(f"source vault not found: {source}")

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    print(f"Building from {source}")
    courses = [build_course(source, config, out) for config in COURSES]

    write_site_index(out, courses)
    write_exam_schedule(out, courses)
    write_about(out)
    write_assets(out)
    write_mkdocs(out, courses)

    print(f"Wrote {out.parent}/mkdocs.yml and {out}")


if __name__ == "__main__":
    main()
