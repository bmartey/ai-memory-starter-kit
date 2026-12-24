import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import backup, install, privacy_check, reindex


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def test_reindex_lists_projects_newest_first_and_can_repeat(self):
        shutil.copytree(ROOT / "memory", self.tmp / "memory")
        (self.tmp / "memory/projects/new.md").write_text("---\ntitle: New\nstatus: Live\n---\n<!-- added: 2026-02-01 -->\n", encoding="utf-8")
        reindex.rebuild(self.tmp, "projects", True)
        page = self.tmp / "memory/projects.md"
        first = page.read_text(encoding="utf-8")
        self.assertLess(first.index("[New]"), first.index("[Recipe Box"))
        self.assertNotIn("_template", first.split(reindex.MARK)[1])
        reindex.rebuild(self.tmp, "projects", True)
        self.assertEqual(first, page.read_text(encoding="utf-8"))

    def test_install_fills_in_folder_and_keeps_existing_skills(self):
        mine = self.tmp / ".claude/skills/pm/SKILL.md"
        mine.parent.mkdir(parents=True)
        mine.write_text("my own", encoding="utf-8")
        install.install(self.tmp, dry_run=True)
        self.assertFalse((self.tmp / ".agents").exists())
        install.install(self.tmp)
        install.install(self.tmp)
        self.assertEqual(mine.read_text(encoding="utf-8"), "my own")
        text = (self.tmp / ".agents/skills/wl/SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\nname: wl\n"))
        self.assertNotIn("{{VAULT}}", text)

    def test_remove_takes_out_only_our_skills(self):
        mine = self.tmp / ".claude/skills/pm/SKILL.md"
        mine.parent.mkdir(parents=True)
        mine.write_text("my own", encoding="utf-8")
        install.install(self.tmp)
        extra = self.tmp / ".agents/skills/wl/notes.txt"
        extra.write_text("keep", encoding="utf-8")
        before = len(install.remove(self.tmp, dry_run=True))
        self.assertTrue((self.tmp / ".agents/skills/sc/SKILL.md").exists())
        self.assertEqual(len(install.remove(self.tmp)), before)
        left = sorted(p.relative_to(self.tmp).as_posix() for p in self.tmp.rglob("*") if p.is_file())
        self.assertEqual(left, [".agents/skills/wl/notes.txt", ".claude/skills/pm/SKILL.md"])
        self.assertEqual(install.remove(self.tmp), [])

    def test_every_code_is_complete_and_in_the_readme(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        install.install(self.tmp)
        codes = [p.parent.name for p in (ROOT / "shortcuts").glob("*/SKILL.md")]
        self.assertGreaterEqual(len(codes), 13)
        for code in codes:
            text = (self.tmp / f".agents/skills/{code}/SKILL.md").read_text(encoding="utf-8")
            self.assertRegex(text, rf'\A---\nname: {code}\ndescription: "[^"\n]{{20,}}"\n---\n')
            self.assertNotIn("{{", text)
            self.assertIn(f"| `{code.upper()}` |", readme)

    def test_written_files_use_the_same_line_endings_everywhere(self):
        shutil.copytree(ROOT / "memory", self.tmp / "memory")
        reindex.rebuild(self.tmp, "projects", True)
        self.assertNotIn(b"\r\n", (self.tmp / "memory/projects.md").read_bytes().split(b"list:start")[1])

    def test_backup_leaves_out_secrets_and_keeps_newest(self):
        project, store = self.tmp / "app", self.tmp / "store"
        (project / ".git").mkdir(parents=True)
        for name in ("main.py", ".env", ".env.example", "site.key", ".git/config"):
            (project / name).write_text("x", encoding="utf-8")
        store.mkdir()
        (store / "app-notes.zip").write_text("not a backup", encoding="utf-8")
        made = [backup.backup(project, store, keep=2)[0] for _ in range(3)]
        self.assertEqual([p.exists() for p in made], [False, True, True])
        self.assertTrue((store / "app-notes.zip").exists())
        with zipfile.ZipFile(made[-1]) as archive:
            self.assertEqual(sorted(archive.namelist()), [".env.example", "main.py"])

    def test_privacy_check_finds_problems(self):
        at = "@"
        (self.tmp / "a.md").write_text(f"me{at}example.com\n10.1" + ".2.3\nacme corp\nfine\n", encoding="utf-8")
        (self.tmp / ".env").write_text("X=1", encoding="utf-8")
        found, _ = privacy_check.check(self.tmp, ["Acme Corp"])
        self.assertEqual(len(found), 4)

    def test_this_kit_is_clean(self):
        self.assertEqual(privacy_check.check(ROOT), ([], []))


if __name__ == "__main__":
    unittest.main()
