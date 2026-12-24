"""Look for private details before you share a folder.

Usage: python tools/privacy_check.py [folder] [--words FILE]
Exits with 1 if it finds anything. It does not check Git history.
"""
import argparse
import os
import re
from pathlib import Path

PATTERNS = {
    "email address": r"[\w.+-]+@[\w-]+\.[\w.-]*[A-Za-z]",
    "private network address": r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "access key": r"\b(?:AKIA[0-9A-Z]{16}|gh[pousr]_\w{30,}|github_pat_\w{30,}|sk-[\w-]{20,}|xox[abprs]-[\w-]{10,})",
    "password or token": r"(?i)\b(?:password|passwd|secret|token|api_?key)\b[\"']?\s*[:=]\s*[\"']?[^\s\"'<>\[\]{}()]{6,}",
    "home folder path": r"(?i)(?:[a-z]:[\\/]+users[\\/]+|/home/|/Users/)[\w.-]+",
}
SKIP_FOLDERS = {".git", "backups", "__pycache__", "node_modules", ".venv", "venv"}
SKIP_FILES = {"private-words.txt"}


def check(root, words=()):
    patterns = [(name, re.compile(pattern)) for name, pattern in PATTERNS.items()]
    patterns += [("private word", re.compile(rf"(?<!\w){re.escape(w)}(?!\w)", re.I)) for w in words]
    found, unread = [], []
    for folder, folders, files in os.walk(root):
        folders[:] = [f for f in folders if f not in SKIP_FOLDERS]
        for name in sorted(files):
            path = Path(folder) / name
            place = path.relative_to(root).as_posix()
            if name in SKIP_FILES:
                continue
            if name.startswith(".env") and name != ".env.example":
                found.append((place, 0, "settings file with possible secrets"))
                continue
            for label, pattern in patterns:
                if pattern.search(place):
                    found.append((place, 0, f"{label} in the file name"))
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except UnicodeDecodeError:
                unread.append(place)
                continue
            for number, line in enumerate(lines, 1):
                found += [(place, number, label) for label, pattern in patterns if pattern.search(line)]
    return found, unread


if __name__ == "__main__":
    here = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Look for private details before you share a folder.")
    parser.add_argument("folder", nargs="?", type=Path, default=here)
    parser.add_argument("--words", type=Path, default=here / "private-words.txt")
    options = parser.parse_args()
    words = []
    if options.words.exists():
        words = [w.strip() for w in options.words.read_text(encoding="utf-8").splitlines() if w.strip() and not w.startswith("#")]
    else:
        print("Note: there is no private-words.txt, so your own names were not checked.")
    found, unread = check(options.folder, words)
    for place, number, label in found:
        print(f"{place}:{number}: {label}")
    for place in unread:
        print(f"Not a text file, check it yourself: {place}")
    print(f"{len(found)} possible problem(s) found.")
    raise SystemExit(1 if found else 0)
