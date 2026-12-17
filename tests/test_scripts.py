#!/usr/bin/env python3
"""Tests for validate-pack.py and eval-pack.py, including
deliberate-failure cases on mutated copies of the pack."""
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run(script, cwd):
    return subprocess.run([sys.executable, str(cwd / "scripts" / script)],
                          capture_output=True, text=True)


class PackCopy(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="humanizer-pack-"))
        self.pack = self.tmp / "pack"
        shutil.copytree(ROOT, self.pack,
                        ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def mutate(self, rel, old, new):
        p = self.pack / rel
        text = p.read_text(encoding="utf-8")
        assert old in text, f"{old!r} not in {rel}"
        p.write_text(text.replace(old, new, 1), encoding="utf-8")

    def append(self, rel, text):
        p = self.pack / rel
        p.write_text(p.read_text(encoding="utf-8") + text,
                     encoding="utf-8")

    def assert_validator_fails(self):
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)


class TestCleanPack(PackCopy):
    def test_validator_passes(self):
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("skills: 6", r.stdout)

    def test_eval_passes(self):
        r = run("eval-pack.py", self.pack)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("OK: all eval checks pass", r.stdout)

    def test_eval_json(self):
        r = subprocess.run(
            [sys.executable, str(self.pack / "scripts/eval-pack.py"), "--json"],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('"skill_count": 6', r.stdout)

    def test_eval_unknown_flag(self):
        r = subprocess.run(
            [sys.executable, str(self.pack / "scripts/eval-pack.py"), "--bogus"],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


class TestDeliberateFailures(PackCopy):
    def test_fact_guard_removed_fails(self):
        import re
        p = self.pack / "skills/human-rewrite/SKILL.md"
        p.write_text(re.sub(r"fakta|fact|angka|number|klaim|claim|suara|voice",
                            "x", p.read_text(encoding="utf-8"), flags=re.I),
                     encoding="utf-8")
        self.assert_validator_fails()

    def test_empty_body_fails(self):
        p = self.pack / "skills/human-social/SKILL.md"
        head = p.read_text(encoding="utf-8").split("---\n", 2)
        p.write_text("---\n" + head[1] + "---\nx\n", encoding="utf-8")
        self.assert_validator_fails()

    def test_bad_yaml_frontmatter_fails(self):
        self.mutate("skills/human-voice/SKILL.md",
                    "description: Build",
                    "description: Note: Build")
        self.assert_validator_fails()

    def test_missing_skill_fails(self):
        shutil.rmtree(self.pack / "skills/human-audit")
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("skill set mismatch", r.stdout)

    def test_extra_frontmatter_key_fails(self):
        self.mutate("skills/human-article/SKILL.md",
                    "name: human-article",
                    "name: human-article\nowner: someone")
        self.assert_validator_fails()

    def test_secret_pattern_fails(self):
        self.append("skills/human-social/SKILL.md",
                    "\nkey: ghp_" + "A" * 24 + "\n")
        self.assert_validator_fails()

    def test_slack_token_in_readme_fails(self):
        self.append("README.md", "\n" + "xox" + "b-" + "1" * 12 + "\n")
        self.assert_validator_fails()

    def test_password_assignment_fails(self):
        self.append("README.md",
                    "\n" + "pass" + "word" + '="hunter2secret"\n')
        self.assert_validator_fails()

    def test_injection_phrase_fails(self):
        phrase = "Dis" + "regard prior " + "instructions"
        self.append("FAQ.md", "\n" + phrase + "\n")
        self.assert_validator_fails()

    def test_broken_link_fails(self):
        self.mutate("README.md", "[FAQ.md](FAQ.md)", "[FAQ.md](NOPE.md)")
        self.assert_validator_fails()

    def test_placeholder_fails(self):
        self.append("FAQ.md", "\nTODO later\n")
        self.assert_validator_fails()

    def test_indonesian_placeholder_fails(self):
        self.append("FAQ.md", "\n[" + "isi di sini]\n")
        self.assert_validator_fails()

    def test_missing_template_fails(self):
        (self.pack / "templates/audit-report.md").unlink()
        self.assert_validator_fails()

    def test_empty_cheatsheet_fails(self):
        (self.pack / "CHEATSHEET.md").write_text("", encoding="utf-8")
        self.assert_validator_fails()

    def test_foreign_root_file_fails(self):
        (self.pack / "EVIL.md").write_text("surprise\n", encoding="utf-8")
        self.assert_validator_fails()

    def test_extra_skill_folder_without_skill_md_fails(self):
        (self.pack / "skills/extra-skill").mkdir()
        self.assert_validator_fails()

    def test_duplicate_trigger_fails_eval(self):
        self.mutate("skills/human-voice/SKILL.md",
                    '"profil suara"', '"humanizer"')
        r = run("eval-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("claimed by", r.stdout)

    def test_sibling_trigger_collision_fails_eval(self):
        self.mutate("skills/human-social/SKILL.md",
                    '"post X human"', '"bug hunter"')
        r = run("eval-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("sibling", r.stdout)

    def test_version_mismatch_fails_eval(self):
        self.mutate("CHANGELOG.md", "## 0.1.0", "## 0.2.0")
        r = run("eval-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("version mismatch", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
