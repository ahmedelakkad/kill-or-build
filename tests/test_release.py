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

    def test_claude_code_plugin_version_matches(self):
        """Plugin users only get an update when plugin.json's version changes."""
        import json
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest.get("version"), skill_version(),
                         "Bump .claude-plugin/plugin.json version together with SKILL.md")
        self.assertEqual(manifest.get("name"), "kill-or-build")
        self.assertEqual([p.get("name") for p in market.get("plugins", [])], ["kill-or-build"])
        self.assertTrue((ROOT / "skills" / "kill-or-build" / "SKILL.md").exists())

    def test_gemini_extension_version_matches(self):
        """The Gemini CLI gallery shows the manifest version; keep it in step with SKILL.md."""
        import json
        manifest = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest.get("name"), "kill-or-build")
        self.assertEqual(manifest.get("version"), skill_version(),
                         "Bump gemini-extension.json version together with SKILL.md")
        self.assertTrue(manifest.get("description"))

    def test_every_shipped_region_pack_is_described_everywhere(self):
        """A new pack must show up in the regions table and file tree of every README, and in USAGE."""
        packs = sorted(p.stem for p in (ROOT / "skills" / "kill-or-build" / "references" / "regions").glob("*.md")
                       if not p.stem.startswith("_") and p.stem != "discovery")
        self.assertIn("global", packs)
        readmes = [ROOT / "README.md"] + sorted((ROOT / "docs" / "readme").glob("README_*.md"))
        for p in readmes + [ROOT / "docs" / "USAGE.md"]:
            text = p.read_text(encoding="utf-8")
            for code in packs:
                with self.subTest(file=p.name, pack=code):
                    self.assertRegex(text, rf"(?m)^\| `{re.escape(code)}` \|",
                                     f"{p.name}: add a row for the `{code}` pack to the regions table")
        for p in readmes:
            tree = re.search(r"(?m)^\s+regions/\s+(.+)$", p.read_text(encoding="utf-8"))
            with self.subTest(file=p.name, part="file tree"):
                if tree is None:
                    self.fail(f"{p.name}: no regions/ line in the file tree")
                listed = {x.strip() for x in tree.group(1).split(",")}
                self.assertTrue(set(packs) <= listed, f"{p.name}: file tree is missing {set(packs) - listed}")


if __name__ == "__main__":
    unittest.main()
