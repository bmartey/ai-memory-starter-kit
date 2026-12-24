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
