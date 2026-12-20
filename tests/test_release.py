"""Keep the version, the changelog and the README Status lines in step.

Every version bump must also update CHANGELOG.md and the Status line in README.md
and every translation. This test fails until all of them name the same version.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = re.compile(r"\*\*v(\d+\.\d+\.\d+)\*\*")


def skill_version():
    text = (ROOT / "skills" / "kill-or-build" / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r'^\s*version:\s*"?([\d.]+)"?\s*$', text, re.M)
    if m is None:
        raise AssertionError("SKILL.md has no metadata version")
    return m.group(1)


class ReleaseTests(unittest.TestCase):
    def test_changelog_starts_with_the_current_version(self):
        text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        first = re.search(r"^## (\d+\.\d+\.\d+)", text, re.M)
        self.assertIsNotNone(first, "CHANGELOG.md has no '## x.y.z' entry")
        self.assertEqual(first.group(1), skill_version(),
                         "Add a CHANGELOG.md entry for the version in SKILL.md")

    def test_every_readme_status_names_the_current_version(self):
        readmes = [ROOT / "README.md"] + sorted((ROOT / "docs" / "readme").glob("README_*.md"))
        self.assertGreater(len(readmes), 1)
        for p in readmes:
            with self.subTest(readme=p.name):
                found = STATUS.findall(p.read_text(encoding="utf-8"))
                self.assertEqual(found, [skill_version()],
                                 f"{p.name}: the Status line must name **v{skill_version()}** once. "
                                 "Update what it says, not just the number")


if __name__ == "__main__":
    unittest.main()
