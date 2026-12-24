#!/usr/bin/env python3
"""Fast content scaffolder for rudraasthana.github.io.

Examples:
  python scripts/new.py blog "On Constitutional Silence" --subtitle "Notes on omission" --book leviathan
  python scripts/new.py guide "PowerShell Profile Setup"
  python scripts/new.py typeset "MUN Procedural Handbook"
  python scripts/new.py draft "Half-Baked Argument" --category blog
  python scripts/new.py publish half-baked-argument
  python scripts/new.py book "The Prince" "Niccolo Machiavelli" --category "Political Philosophy"
  python scripts/new.py work "PDF Pipeline" --category Typesetting --stack "XeLaTeX / Python" --featured
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def slugify(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", norm.lower()).strip("-")
    if not slug:
        raise SystemExit(f"Error: could not generate a valid ASCII slug from '{text}'.")
    return slug


def yq(value: str) -> str:
    """Safely double-quote any string for strict YAML front matter."""
    return json.dumps(value, ensure_ascii=False)


def parse_date(raw: str | None) -> str:
    if not raw:
        return dt.date.today().isoformat()
    try:
        dt.date.fromisoformat(raw)
        return raw
    except ValueError as exc:
        raise SystemExit(f"Error: date must be YYYY-MM-DD (got '{raw}').") from exc


def write_file(path: Path, content: str, force: bool, open_editor: bool) -> None:
    if path.exists() and not force:
        raise SystemExit(f"Error: {path.relative_to(ROOT)} already exists. Pass --force to overwrite.")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    rel = path.relative_to(ROOT)
    print(f"[CREATED] {rel}")
    if open_editor:
        code_bin = shutil.which("code") or shutil.which("code.cmd")
        if code_bin:
            subprocess.Popen([code_bin, str(path)])
        else:
            print("[INFO] VS Code CLI ('code') not found in PATH; open the file manually.")


def build_post_frontmatter(
    title: str,
    category: str,
    date_str: str | None,
    subtitle: str | None,
    books: list[str] | None,
) -> str:
    lines = ["---", f"title: {yq(title)}"]
    if subtitle:
        lines.append(f"subtitle: {yq(subtitle)}")
    if date_str:
        lines.append(f"date: {date_str}")
    lines.append(f"categories: [{category}]")
    if books:
        if len(books) == 1:
            lines.append(f"book: {books[0]}")
        else:
            joined = ", ".join(books)
            lines.append(f"books: [{joined}]")
    lines.append("---")
    lines.append("")
    lines.append("Write here.")
    lines.append("")
    return "\n".join(lines)


def cmd_post(args: argparse.Namespace, category: str) -> None:
    date_str = parse_date(args.date)
    slug = slugify(args.title)
    dest = ROOT / "_posts" / category / f"{date_str}-{slug}.md"
    body = build_post_frontmatter(args.title, category, date_str, args.subtitle, args.book)
    write_file(dest, body, args.force, args.open)


def cmd_draft(args: argparse.Namespace) -> None:
    slug = slugify(args.title)
    dest = ROOT / "_drafts" / f"{slug}.md"
    body = build_post_frontmatter(args.title, args.category, None, args.subtitle, args.book)
    write_file(dest, body, args.force, args.open)


def cmd_publish(args: argparse.Namespace) -> None:
    raw = args.draft
    candidate = Path(raw)
    if not candidate.exists():
        slug = slugify(raw.removesuffix(".md"))
        candidate = ROOT / "_drafts" / f"{slug}.md"
    if not candidate.exists():
        raise SystemExit(f"Error: draft not found at '{raw}' or '_drafts/{slugify(raw)}.md'.")

    text = candidate.read_text(encoding="utf-8")
    fm_match = re.match(r"\A---\r?\n(.*?)\r?\n---(.*)\Z", text, re.S)
    if not fm_match:
        raise SystemExit("Error: draft is missing valid YAML front matter delimited by ---.")

    fm, rest = fm_match.group(1), fm_match.group(2)
    cat_match = re.search(r"(?m)^categories:\s*\[?\s*([a-zA-Z0-9_-]+)", fm)
    category = args.category or (cat_match.group(1) if cat_match else "blog")
    date_str = parse_date(args.date)

    if re.search(r"(?m)^date:\s*", fm):
        fm = re.sub(r"(?m)^date:\s*.*$", f"date: {date_str}", fm)
    else:
        fm = fm.rstrip() + f"\ndate: {date_str}"

    if not cat_match:
        fm = fm.rstrip() + f"\ncategories: [{category}]"

    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", candidate.stem)
    dest = ROOT / "_posts" / category / f"{date_str}-{slug}.md"
    if dest.exists() and not args.force:
        raise SystemExit(f"Error: {dest.relative_to(ROOT)} already exists. Pass --force to overwrite.")

    dest.parent.mkdir(parents=True, exist_ok=True)
    new_content = f"---\n{fm.strip()}\n---{rest}"
    with dest.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(new_content)

    candidate.unlink()
    print(f"[PUBLISHED] {candidate.relative_to(ROOT)} -> {dest.relative_to(ROOT)}")
    if args.open:
        code_bin = shutil.which("code") or shutil.which("code.cmd")
        if code_bin:
            subprocess.Popen([code_bin, str(dest)])


def cmd_book(args: argparse.Namespace) -> None:
    slug = slugify(args.title)
    dest = ROOT / "_books" / f"{slug}.md"
    year = args.year or dt.date.today().year
    lines = [
        "---",
        f"title: {yq(args.title)}",
        f"author: {yq(args.author)}",
        f"year: {year}",
        f"category: {yq(args.category)}",
        f"status: {yq(args.status)}",
    ]
    if args.edition:
        lines.append(f"edition: {yq(args.edition)}")
    lines.append(f"note: {yq(args.note or 'One-sentence annotation.')}")
    lines.append("---")
    lines.append("")
    write_file(dest, "\n".join(lines), args.force, args.open)


def cmd_work(args: argparse.Namespace) -> None:
    slug = slugify(args.title)
    date_str = parse_date(args.date)
    dest = ROOT / "_works" / f"{slug}.md"
    lines = [
        "---",
        f"title: {yq(args.title)}",
        f"subtitle: {yq(args.subtitle or 'Short one-line project descriptor')}",
        f"category: {yq(args.category)}",
        f"date: {date_str}",
        f"stack: {yq(args.stack)}",
        f"featured: {'true' if args.featured else 'false'}",
    ]
    if args.format:
        lines.append(f"format: {args.format}")
    if args.thumb:
        lines.append(f"thumb: {yq(args.thumb)}")
    if args.repo:
        lines.append(f"repo_url: {yq(args.repo)}")
    lines.extend([
        f"summary: {yq(args.summary or 'Concise summary for the catalog card.')}",
        "specs:",
        '  - label: "Stack"',
        f"    value: {yq(args.stack)}",
        "---",
        "",
        "Project notes and design rationale.",
        "",
    ])
    write_file(dest, "\n".join(lines), args.force, args.open)


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold content for rudraasthana.github.io")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for cat in ("blog", "guide", "typeset"):
        p = sub.add_parser(cat, help=f"Create a new {cat} post in _posts/{cat}/")
        p.add_argument("title", help="Post title")
        p.add_argument("--subtitle", help="Optional subtitle")
        p.add_argument("--date", help="Date in YYYY-MM-DD (defaults to today; use past dates for backfilling)")
        p.add_argument("--book", action="append", help="Book slug for automatic /reading/ backlink (repeatable)")
        p.add_argument("--open", action="store_true", help="Open the new file in VS Code")
        p.add_argument("--force", action="store_true", help="Overwrite if file exists")

    p_draft = sub.add_parser("draft", help="Create a new draft in _drafts/")
    p_draft.add_argument("title", help="Draft title")
    p_draft.add_argument("--category", default="blog", choices=["blog", "guide", "typeset"])
    p_draft.add_argument("--subtitle", help="Optional subtitle")
    p_draft.add_argument("--book", action="append", help="Book slug for backlink (repeatable)")
    p_draft.add_argument("--open", action="store_true", help="Open in VS Code")
    p_draft.add_argument("--force", action="store_true", help="Overwrite if file exists")

    p_pub = sub.add_parser("publish", help="Promote a draft from _drafts/ into _posts/")
    p_pub.add_argument("draft", help="Draft slug or path inside _drafts/")
    p_pub.add_argument("--date", help="Publish date YYYY-MM-DD (defaults to today)")
    p_pub.add_argument("--category", choices=["blog", "guide", "typeset"], help="Override category")
    p_pub.add_argument("--open", action="store_true", help="Open promoted file in VS Code")
    p_pub.add_argument("--force", action="store_true", help="Overwrite if destination exists")

    p_book = sub.add_parser("book", help="Add a book entry in _books/")
    p_book.add_argument("title", help="Book title")
    p_book.add_argument("author", help="Book author")
    p_book.add_argument("--year", type=int, help="Year read (defaults to current year)")
    p_book.add_argument("--category", default="Philosophy", help="Field / category")
    p_book.add_argument("--status", default="Read", help="Read, In Progress, or Reference")
    p_book.add_argument("--edition", help="Optional edition/publisher")
    p_book.add_argument("--note", help="Short annotation for /reading/ card")
    p_book.add_argument("--open", action="store_true", help="Open in VS Code")
    p_book.add_argument("--force", action="store_true", help="Overwrite if file exists")

    p_work = sub.add_parser("work", help="Add a work dossier in _works/")
    p_work.add_argument("title", help="Project title")
    p_work.add_argument("--subtitle", help="Optional subtitle")
    p_work.add_argument("--category", default="Design", help="Design, Typesetting, Scripts, Video, Web & Editorial")
    p_work.add_argument("--stack", default="Jekyll / CSS", help="Tools or format summary")
    p_work.add_argument("--date", help="Date YYYY-MM-DD (defaults to today)")
    p_work.add_argument("--format", choices=["a4", "square"], help="Optional non-16:10 thumbnail aspect")
    p_work.add_argument("--thumb", help="Path such as /assets/img/name.webp")
    p_work.add_argument("--repo", help="Optional GitHub repo URL")
    p_work.add_argument("--summary", help="Short card description")
    p_work.add_argument("--featured", action="store_true", help="Feature on homepage Selected Works grid")
    p_work.add_argument("--open", action="store_true", help="Open in VS Code")
    p_work.add_argument("--force", action="store_true", help="Overwrite if file exists")

    args = parser.parse_args()
    if args.cmd in ("blog", "guide", "typeset"):
        cmd_post(args, args.cmd)
    elif args.cmd == "draft":
        cmd_draft(args)
    elif args.cmd == "publish":
        cmd_publish(args)
    elif args.cmd == "book":
        cmd_book(args)
    elif args.cmd == "work":
        cmd_work(args)


if __name__ == "__main__":
    main()
