"""Rebuild the lists in memory/projects.md and memory/decisions.md.

Usage: python tools/reindex.py [memory kit folder]
"""
import re
import sys
from pathlib import Path

MARK = "<!-- list:start (made by tools/reindex.py; do not edit below this line) -->"


def details(path):
    text = path.read_text(encoding="utf-8")
    header = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r"(?m)^(\w+):\s*(.+)$", header.group(1))) if header else {}
    dates = re.findall(r"<!--\s*(?:added|updated):\s*(\d{4}-\d\d-\d\d)", text)
    clean = lambda value: value.strip().strip("\"'").replace("|", "/")
    return clean(meta.get("title", path.stem)), clean(meta.get("status", "")), max(dates, default="")


def rebuild(root, name, with_status):
    page = root / "memory" / f"{name}.md"
    rows = []
    for path in (root / "memory" / name).glob("*.md"):
        if not path.name.startswith("_"):
            title, status, last = details(path)
            rows.append((last, title, status, f"{name}/{path.name}"))
    rows.sort(key=lambda row: (row[0], row[1]), reverse=True)

    text = page.read_text(encoding="utf-8")
    if MARK not in text:
        sys.exit(f"{page} has no list marker, so it was left alone. Add this line where the list should go:\n{MARK}")
    lines = ["| Name | Status | Last dated |", "|---|---|---|"] if with_status else ["| Name | Last dated |", "|---|---|"]
    for last, title, status, link in rows:
        lines.append(f"| [{title}]({link}) | {status} | {last} |" if with_status else f"| [{title}]({link}) | {last} |")
    page.write_text(text.split(MARK)[0] + MARK + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return len(rows)


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    print(f"Listed {rebuild(root, 'projects', True)} project(s) and {rebuild(root, 'decisions', False)} decision file(s).")


if __name__ == "__main__":
    main()
