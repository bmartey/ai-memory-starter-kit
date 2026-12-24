"""Install the short codes as skills for Claude Code and tools that read ~/.agents/skills.

Usage: python tools/install.py [--dry-run] [--home FOLDER]
"""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = "<!-- installed by ai-memory-starter-kit -->"


def install(home, dry_run=False):
    results = []
    for source in sorted((ROOT / "shortcuts").glob("*/SKILL.md")):
        text = source.read_text(encoding="utf-8").replace("{{VAULT}}", ROOT.as_posix()) + "\n" + MARK + "\n"
        for folder in (".claude", ".agents"):
            skill = home / folder / "skills" / source.parent.name
            target = skill / "SKILL.md"
            ours = target.exists() and MARK in target.read_text(encoding="utf-8")
            if skill.exists() and not ours:
                results.append(("skipped, you already have one", target))
                continue
            if not dry_run:
                skill.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8")
            results.append(("would install" if dry_run else "installed", target))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Install the short codes.")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen and change nothing")
    parser.add_argument("--home", type=Path, default=Path.home(), help="install under this folder instead of your home folder")
    options = parser.parse_args()
    for result, path in install(options.home, options.dry_run):
        print(f"{result}: {path}")
