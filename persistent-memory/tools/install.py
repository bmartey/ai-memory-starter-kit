"""Install the short codes as skills for Claude Code and tools that read ~/.agents/skills.

Usage: python tools/install.py [--dry-run] [--remove] [--home FOLDER]
"""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]     # the persistent-memory folder this script is in
MARK = "<!-- installed by ai-memory-starter-kit -->"


def is_ours(target):
    return target.exists() and MARK in target.read_text(encoding="utf-8")


def install(home, dry_run=False):
    results = []
    python = "python" if shutil.which("python") else "python3"
    for source in sorted((ROOT / "shortcuts").glob("*/SKILL.md")):
        text = source.read_text(encoding="utf-8").replace("{{VAULT}}", ROOT.as_posix()).replace("{{PYTHON}}", python)
        text += "\n" + MARK + "\n"
        for folder in (".claude", ".agents"):
            skill = home / folder / "skills" / source.parent.name
            target = skill / "SKILL.md"
            if skill.exists() and not is_ours(target):
                results.append(("skipped, you already have one", target))
                continue
            if not dry_run:
                skill.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8", newline="\n")
            results.append(("would install" if dry_run else "installed", target))
    return results


def remove(home, dry_run=False):
    """Take out only the skills this kit installed. Your notes are not touched."""
    results = []
    for folder in (".claude", ".agents"):
        for target in sorted((home / folder / "skills").glob("*/SKILL.md")):
            if is_ours(target):
                if not dry_run:
                    target.unlink()
                    if not any(target.parent.iterdir()):
                        target.parent.rmdir()
                results.append(("would remove" if dry_run else "removed", target))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Install the short codes.")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen and change nothing")
    parser.add_argument("--remove", action="store_true", help="remove the short codes this kit installed")
    parser.add_argument("--home", type=Path, default=Path.home(), help="install under this folder instead of your home folder")
    options = parser.parse_args()
    if (ROOT.parent / "setup_memory.py").exists() and not options.remove:
        raise SystemExit("This is the kit's own copy. Run setup_memory.py first, so the codes use your persistent-memory folder.")
    results = (remove if options.remove else install)(options.home, options.dry_run)
    for result, path in results:
        print(f"{result}: {path}")
    if not results:
        print("Nothing to do.")
