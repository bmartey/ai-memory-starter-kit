"""Create your persistent-memory folder and install the short codes. Run it again to update.

Usage: python setup_memory.py [WHERE] [--dry-run] [--home FOLDER]

WHERE is the folder you keep your work in. If you leave it out, persistent-memory is made next to this kit.
Your notes are never replaced. When you update, any kit file that differs is saved in persistent-memory/replaced first.
"""
import argparse
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

KIT = Path(__file__).resolve().parent
SOURCE = KIT / "persistent-memory"
NAME = "persistent-memory"
# Files that belong to the kit. Everything else in the folder is yours once it exists.
# Templates are added if they are missing, and never replaced.
KIT_FOLDERS = ("agents", "shortcuts", "tools")
TEMPLATES = "templates"
KIT_FILES = ("AGENTS.md", "CLAUDE.md", "GEMINI.md", ".gitignore", "private-words.example.txt", "projects/_template.md")


def is_kit_file(rel):
    return rel.parts[0] in KIT_FOLDERS or rel.as_posix() in KIT_FILES


def plan(target):
    """Return (new files, changed kit files), as paths inside the folder."""
    first_time = not target.exists() or not any(target.iterdir())
    if not first_time and not ((target / "START.md").exists() and (target / "tools/install.py").exists()):
        raise SystemExit(f"{target} already exists and was not made by this kit. Move it, or choose another place.")
    new, changed = [], []
    for path in sorted(SOURCE.rglob("*")):
        rel = path.relative_to(SOURCE)
        if not path.is_file() or "__pycache__" in rel.parts or not (first_time or is_kit_file(rel) or rel.parts[0] == TEMPLATES):
            continue
        if not (target / rel).exists():
            new.append(rel)
        elif is_kit_file(rel) and (target / rel).read_bytes().replace(b"\r\n", b"\n") != path.read_bytes().replace(b"\r\n", b"\n"):
            changed.append(rel)
    return new, changed


def create(target, dry_run=False):
    new, changed = plan(target)
    if dry_run:
        return new, changed, None
    saved = target / "replaced" / f"{datetime.now():%Y%m%d-%H%M%S-%f}" if changed else None
    for rel in changed:
        (saved / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(target / rel, saved / rel)
    for rel in new + changed:
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE / rel, target / rel)
    return new, changed, saved


def main():
    parser = argparse.ArgumentParser(description="Create your persistent-memory folder and install the short codes.")
    parser.add_argument("where", nargs="?", type=Path, default=KIT.parent, help="the folder you keep your work in")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen and change nothing")
    parser.add_argument("--home", type=Path, help="install the short codes under this folder instead of your home folder")
    options = parser.parse_args()
    where = options.where.resolve()
    if not where.is_dir() and where.name != NAME:
        raise SystemExit(f"Folder not found: {where}")
    target = where if where.name == NAME else where / NAME
    if target == SOURCE or KIT in target.parents:
        raise SystemExit("Choose a place outside this kit, so an update cannot touch your notes.")
    new, changed, saved = create(target, options.dry_run)
    print(f"{'Would use' if options.dry_run else 'Your memory folder'}: {target}")
    print(f"{len(new)} new file(s), {len(changed)} updated file(s). Notes you already had were left alone.")
    if saved:
        print(f"The older versions are in {saved}")
    if options.dry_run:
        return
    command = [sys.executable, str(target / "tools/install.py")] + (["--home", str(options.home.resolve())] if options.home else [])
    sys.stdout.flush()
    if subprocess.run(command).returncode:
        raise SystemExit("The folder is ready, but the short codes were not installed. See the message above.")
    print("\nNext:")
    print(f"1. Open {target / 'START.md'} and replace the text in [brackets].")
    print("2. Start a new chat with your AI assistant and send PM.")
    print("3. Send NP and a project's folder to add your first project.")


if __name__ == "__main__":
    main()
