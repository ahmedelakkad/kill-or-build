"""Checks that keep the skill installable by registry installers.

Some installers (Hermes, for one) fetch every support path SKILL.md mentions and reject the
whole bundle if a mentioned path is a directory instead of a file.
"""
import re
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent / "skills" / "kill-or-build"
PATH_RE = re.compile(r"\b((?:references|scripts|templates|assets)/[^\s`'\"()\[\]<>,;]*)")


class SkillPackagingTests(unittest.TestCase):
    def test_every_support_path_in_skill_md_is_a_file(self):
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        checked = 0
        for raw in PATH_RE.findall(text):
            path = raw.rstrip(".:")
            if path.endswith("/") or "<" in raw:
                self.fail(f"SKILL.md mentions a folder, not a file: {raw!r}")
            if not path or path.endswith("-"):
                continue
            checked += 1
            with self.subTest(path=path):
                self.assertTrue((SKILL_DIR / path).is_file(), f"{path} is not a file in the skill folder")
        self.assertGreater(checked, 3)

    def test_no_symlinks_in_skill_folder(self):
        self.assertEqual([p for p in SKILL_DIR.rglob("*") if p.is_symlink()], [])


if __name__ == "__main__":
    unittest.main()
