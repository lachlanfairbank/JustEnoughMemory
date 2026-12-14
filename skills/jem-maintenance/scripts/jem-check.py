# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py>=3,<5", "PyYAML>=6,<7"]
# ///
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

LABELS = ("Runs on", "Depends on", "Routes through", "Stores on", "Governed by")
RELATION = re.compile(r"^(" + "|".join(LABELS) + r"):", re.I)
MD = MarkdownIt("commonmark").enable("table")


def slug(text):
    return re.sub(r"[^\w -]", "", text.strip().lower()).replace(" ", "-")


def parse(text, report):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        end = next(
            (
                i
                for i, line in enumerate(lines[1:], 1)
                if line.rstrip() in ("---", "...")
            ),
            None,
        )
        if end is None:
            report(1, "unterminated frontmatter")
        else:
            try:
                data = yaml.safe_load("\n".join(lines[1:end]))
                if data is not None and not isinstance(data, dict):
                    report(1, "expected a YAML mapping")
            except yaml.YAMLError as exc:
                mark = getattr(exc, "problem_mark", None)
                report(mark.line + 2 if mark else 1, "invalid YAML")
            lines[: end + 1] = [""] * (end + 1)
    headings = set()
    links = []
    source = ""
    tokens = MD.parse("\n".join(lines))
    for i, token in enumerate(tokens):
        if token.type != "inline":
            continue
        parts = token.children or []
        line = token.map[0] + 1 if token.map else 1
        if tokens[i - 1].type == "heading_open":
            title = "".join(
                p.content for p in parts if p.type in ("text", "code_inline")
            )
            base = slug(title)
            anchor = base
            n = 0
            while anchor in headings:
                n += 1
                anchor = f"{base}-{n}"
            headings.add(anchor)
            source = anchor if tokens[i - 1].tag != "h1" else ""
        match = RELATION.match(token.content)
        relation = None
        if match and lines[line - 1].lstrip().startswith(("-", "*", "+")):
            relation = match[1]
            if (
                relation not in LABELS
                or not re.fullmatch(
                    r"- [^:]+: \[[^\]]+\]\(\S+\)", lines[line - 1].strip()
                )
                or sum(p.type == "link_open" for p in parts) != 1
                or "\n" in token.content
            ):
                report(
                    line,
                    "expected one typed Markdown link, e.g. - Depends on: [Name](note.md)",
                )
        for part in parts:
            if part.type in ("softbreak", "hardbreak"):
                line += 1
            if part.type == "link_open":
                links.append((line, part.attrGet("href"), source, relation))
    return headings, links


def check(root, index, skip, search_dirs):
    notes = {}
    errors = warnings = 0
    edges = defaultdict(set)
    relations = set()

    def report(number, message, warning=False):
        nonlocal errors, warnings
        warnings += int(warning)
        errors += int(not warning)
        level = "warning" if warning else "error"
        print(f"{path.relative_to(root)}:{number}: {level}: {message}")

    for path in sorted(root.rglob("*")):
        if path.suffix.lower() != ".md" or any(
            p.startswith(".") for p in path.relative_to(root).parts
        ):
            continue
        if path.is_symlink() or not path.is_file():
            continue
        try:
            notes[path] = parse(path.read_text(encoding="utf-8-sig"), report)
        except (OSError, UnicodeError):
            report(1, "cannot read UTF-8 note")
    if index not in notes or not skip.issubset(notes):
        print(
            "Index and skipped paths must name readable Markdown files under the root.",
            file=sys.stderr,
        )
        return 2
    for path, (_, links) in notes.items():
        if path in skip:
            continue
        for line, href, source, label in links:
            if re.match(r"^(?:[a-zA-Z][\w+.-]*:|/)", href):
                if label:
                    report(line, "relationship needs a local note")
                continue
            url = urlsplit(href)
            try:
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
            except (ValueError, OSError, RuntimeError):
                report(line, "invalid local path")
                continue
            if not target.is_relative_to(root):
                if label:
                    report(line, "relationship outside JEM")
                continue
            if target not in notes:
                if label or not target.exists():
                    report(line, f"missing note or target: {url.path}")
                continue
            edges[path].add(target)
            anchor = unquote(url.fragment)
            if (
                anchor
                and anchor not in notes[target][0]
                and (label or slug(anchor) not in notes[target][0])
            ):
                report(line, f"missing heading: {url.path}#{anchor}")
            if label:
                key = (path, source, label, target, anchor)
                if (path, source) == (target, anchor):
                    report(line, "relationship points to itself")
                if key in relations:
                    report(line, "duplicate relationship")
                relations.add(key)
    visited = set()
    pending = [index]
    while pending:
        path = pending.pop()
        if path not in visited:
            visited.add(path)
            pending.extend(edges[path] - visited)
    for path in sorted(notes.keys() - visited - skip):
        if not search_dirs.intersection(path.parents):
            report(1, "no Markdown route from index", warning=True)
    print(
        f"{len(notes)} notes, {len(skip)} skipped link sources, {len(relations)} relationships, {errors} errors, {warnings} warnings"
    )
    return int(bool(errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Check local JEM Markdown structure without changing notes."
    )
    parser.add_argument("root", type=Path)
    parser.add_argument(
        "--index", default="index.md", help="entry note relative to root"
    )
    parser.add_argument(
        "--search-dir",
        action="append",
        default=["ledger"],
        metavar="DIR",
        help="additional directory reached by search rather than links (ledger is included)",
    )
    parser.add_argument(
        "--skip-links",
        action="append",
        default=[],
        metavar="NOTE",
        help="skip outgoing links of a historical note relative to root",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    sys.exit(
        check(
            root,
            root / args.index,
            {root / name for name in args.skip_links},
            {root / name for name in args.search_dir},
        )
    )
