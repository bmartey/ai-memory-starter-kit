import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "persistent-memory"
sys.path[:0] = [str(ROOT), str(VAULT / "tools")]
import backup, install, privacy_check, reindex, setup_memory, site_check


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def test_reindex_lists_projects_newest_first_and_can_repeat(self):
        shutil.copytree(VAULT, self.tmp / "v")
        (self.tmp / "v/projects/new.md").write_text("---\ntitle: New\nstatus: Live\n---\n<!-- added: 2026-02-01 -->\n", encoding="utf-8")
        reindex.rebuild(self.tmp / "v", "projects", True)
        page = self.tmp / "v/projects.md"
        first = page.read_text(encoding="utf-8")
        self.assertLess(first.index("[New]"), first.index("[Recipe Box"))
        self.assertNotIn("_template", first.split(reindex.MARK)[1])
        reindex.rebuild(self.tmp / "v", "projects", True)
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
        codes = [p.parent.name for p in (VAULT / "shortcuts").glob("*/SKILL.md")]
        self.assertGreaterEqual(len(codes), 18)
        for code in codes:
            text = (self.tmp / f".agents/skills/{code}/SKILL.md").read_text(encoding="utf-8")
            self.assertRegex(text, rf'\A---\nname: {code}\ndescription: "[^"\n]{{20,}}"\n---\n')
            self.assertNotIn("{{", text)
            self.assertIn(f"| `{code.upper()}` |", readme)

    def test_written_files_use_the_same_line_endings_everywhere(self):
        shutil.copytree(VAULT, self.tmp / "v")
        reindex.rebuild(self.tmp / "v", "projects", True)
        self.assertNotIn(b"\r\n", (self.tmp / "v/projects.md").read_bytes().split(b"list:start")[1])

    def setup(self, *options):
        return subprocess.run([sys.executable, "-B", str(ROOT / "setup_memory.py"), *map(str, options), "--home", str(self.tmp / "home")],
                              capture_output=True, text=True)

    def test_setup_makes_the_folder_and_points_every_code_to_it(self):
        work, mine = self.tmp / "my work", self.tmp / "my work/persistent-memory"
        work.mkdir()
        self.assertEqual(self.setup(work, "--dry-run").returncode, 0)
        self.assertEqual(list(work.iterdir()), [])
        done = self.setup(work)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("Next:", done.stdout)
        for name in ("START.md", "projects/_template.md", "tools/reindex.py", ".gitignore"):
            self.assertTrue((mine / name).exists(), name)
        codes = list((self.tmp / "home/.claude/skills").glob("*/SKILL.md"))
        self.assertEqual(len(codes), len(list((VAULT / "shortcuts").iterdir())))
        for code in codes:
            self.assertIn(f"Memory folder: `{mine.resolve().as_posix()}`", code.read_text(encoding="utf-8"))
        script = subprocess.run([sys.executable, "-B", str(mine / "tools/reindex.py")], cwd=self.tmp, capture_output=True, text=True)
        self.assertIn("Listed 1 project(s)", script.stdout)

    def test_update_keeps_notes_and_saves_changed_kit_files(self):
        mine = self.tmp / "persistent-memory"
        self.assertEqual(self.setup(self.tmp).returncode, 0)
        (mine / "START.md").write_text("my rules", encoding="utf-8")
        (mine / "projects/recipe-box.md").unlink()
        (mine / "templates/app-checklist.md").write_text("my list", encoding="utf-8")
        (mine / "shortcuts/hi").mkdir()
        (mine / "shortcuts/hi/SKILL.md").write_text("my code", encoding="utf-8")
        (mine / "shortcuts/wl/SKILL.md").write_text("my change", encoding="utf-8")
        self.assertEqual(self.setup(mine).returncode, 0)
        self.assertEqual((mine / "START.md").read_text(encoding="utf-8"), "my rules")
        self.assertFalse((mine / "projects/recipe-box.md").exists())
        self.assertEqual((mine / "templates/app-checklist.md").read_text(encoding="utf-8"), "my list")
        self.assertEqual((mine / "shortcuts/hi/SKILL.md").read_text(encoding="utf-8"), "my code")
        self.assertIn("name: wl", (mine / "shortcuts/wl/SKILL.md").read_text(encoding="utf-8"))
        saved = [p for p in (mine / "replaced").rglob("*") if p.is_file()]
        self.assertEqual([p.read_text(encoding="utf-8") for p in saved], ["my change"])
        self.assertIn("0 new file(s), 0 updated", self.setup(self.tmp).stdout)
        shutil.rmtree(mine / "templates")
        self.assertIn("4 new file(s), 0 updated", self.setup(self.tmp).stdout)

    def test_setup_refuses_unsafe_places(self):
        other = self.tmp / "persistent-memory"
        other.mkdir()
        (other / "holiday.txt").write_text("mine", encoding="utf-8")
        for place in (self.tmp, ROOT, VAULT, self.tmp / "missing"):
            self.assertNotEqual(self.setup(place).returncode, 0, place)
        self.assertEqual([p.name for p in other.iterdir()], ["holiday.txt"])
        kit_copy = subprocess.run([sys.executable, "-B", str(VAULT / "tools/install.py"), "--home", str(self.tmp / "h")], capture_output=True, text=True)
        self.assertNotEqual(kit_copy.returncode, 0)
        self.assertFalse((self.tmp / "h").exists())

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

    def test_site_check_grades_what_it_finds(self):
        bad = dict((row[0], row[1]) for row in site_check.grade_headers({"server": "Apache/2.4.1"}, ["sid=private-value; Path=/"]))
        self.assertEqual([k for k, v in bad.items() if v == "Pass"], [])
        self.assertNotIn("private-value", str(site_check.grade_headers({}, ["sid=private-value; Path=/"])))
        good = site_check.grade_headers({"strict-transport-security": "max-age=1", "content-security-policy": "frame-ancestors 'none'",
                                         "x-content-type-options": "nosniff", "referrer-policy": "same-origin", "server": "nginx"},
                                        ["sid=x; Secure; HttpOnly"])
        self.assertEqual({row[1] for row in good}, {"Pass"})
        self.assertEqual([site_check.grade_certificate(d)[1] for d in (-1, 5, 90)], ["Fail", "Look", "Pass"])
        email = lambda spf, dmarc: [row[1] for row in site_check.grade_email(spf, dmarc)]
        self.assertEqual(email('"v=spf1 mx -all"', '"v=DMARC1; p=reject"'), ["Pass", "Pass"])
        self.assertEqual(email('"v=spf1 +all"', '"v=DMARC1; p=none"'), ["Fail", "Look"])
        self.assertEqual(email("", ""), ["Fail", "Fail"])
        self.assertEqual(email(None, None), ["Not checked", "Not checked"])

    def test_site_check_accepts_only_a_domain(self):
        self.assertEqual(site_check.clean_host("https://Example.com/page"), "example.com")
        for wrong in ("localhost", "-type=any", "example.com:22", "a b.com", "127.0." + "0.1"):
            with self.assertRaises(SystemExit):
                site_check.clean_host(wrong)

    def test_document_templates_have_a_title_and_guidance(self):
        pages = list((VAULT / "templates/documents").glob("*.md"))
        self.assertGreaterEqual(len(pages), 3)
        for page in pages:
            text = page.read_text(encoding="utf-8")
            self.assertRegex(text, r"\A# .+\[app name\]\n\n\[Reader: ", page.name)
            for section in text.split("\n## ")[1:]:
                self.assertRegex(section, r"\A.+\n\n\[.+\]\s*\Z", page.name)

    def test_this_kit_is_clean(self):
        self.assertEqual(privacy_check.check(ROOT), ([], []))


if __name__ == "__main__":
    unittest.main()
