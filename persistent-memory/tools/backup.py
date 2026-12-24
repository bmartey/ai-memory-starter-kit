"""Zip a project folder and keep the newest three backups of it.

Usage: python tools/backup.py PROJECT_FOLDER [--to FOLDER] [--keep 3]
Leaves out .env files, keys, .git and folders that can be rebuilt.
"""
import argparse
import os
import re
import zipfile
from datetime import datetime
from pathlib import Path

SKIP_FOLDERS = {".git", "node_modules", "vendor", "__pycache__", ".venv", "venv"}


def is_secret(name):
    name = name.lower()
    return (name.startswith(".env") and name != ".env.example") or name.endswith((".key", ".pem", ".pfx"))


def backup(project, to, keep=3):
    project, to = Path(project).resolve(), Path(to).resolve()
    if not project.is_dir():
        raise SystemExit(f"Not a folder: {project}")
    if keep < 1:
        raise SystemExit("--keep must be at least 1")
    to.mkdir(parents=True, exist_ok=True)
    target = to / f"{project.name}-{datetime.now():%Y%m%d-%H%M%S-%f}.zip"
    partial = target.with_suffix(".partial")
    with zipfile.ZipFile(partial, "w", zipfile.ZIP_DEFLATED) as archive:
        for folder, folders, files in os.walk(project):
            here = Path(folder)
            folders[:] = [f for f in folders if f not in SKIP_FOLDERS and (here / f).resolve() != to]
            for name in files:
                path = here / name
                if not is_secret(name) and path != partial:
                    archive.write(path, path.relative_to(project))
    with zipfile.ZipFile(partial) as archive:
        if archive.testzip():
            raise SystemExit("The new backup is damaged. Older backups were kept.")
    partial.rename(target)
    pattern = re.compile(re.escape(project.name) + r"-\d{8}-\d{6}-\d{6}\.zip")
    old = sorted(p for p in to.iterdir() if pattern.fullmatch(p.name))[:-keep]
    for path in old:
        path.unlink()
    return target, old


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Back up a project folder.")
    parser.add_argument("project")
    parser.add_argument("--to", default=Path(__file__).resolve().parents[1] / "backups")
    parser.add_argument("--keep", type=int, default=3)
    options = parser.parse_args()
    made, removed = backup(options.project, options.to, options.keep)
    print(f"Saved: {made}")
    for path in removed:
        print(f"Removed old backup: {path.name}")
