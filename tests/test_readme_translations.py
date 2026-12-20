"""Checks that README translations stay in sync with the English README.

Translations may reword prose, but commands, config, links and structure must match.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
TRANS_DIR = ROOT / "docs" / "readme"

FENCE = re.compile(r"^```(\w*)\n(.*?)^```", re.S | re.M)
# Blocks that must be byte-identical. `text` blocks (example prompts, folder trees) may be translated.
STRICT_LANGS = {"bash", "json", "yaml", "powershell", "sh"}
LINK = re.compile(r"\]\(([^)\s]+)\)|(?:href|src)=\"([^\"]+)\"")
ANCHOR_ID = re.compile(r"<a id=\"([^\"]+)\"></a>")


def strict_blocks(text):
    return [body for lang, body in FENCE.findall(text) if lang in STRICT_LANGS]


def links(text):
    out = []
    for a, b in LINK.findall(text):
        out.append(a or b)
    return out


def headings(text):
    no_code = FENCE.sub("", text)
    return [len(m.group(1)) for m in re.finditer(r"^(#{1,6}) ", no_code, re.M)]


def table_rows(text):
    no_code = FENCE.sub("", text)
    return sum(1 for line in no_code.splitlines() if line.startswith("|"))


def language_bar(text):
    m = re.search(r"<sub>(.*?)</sub>", text)
    return m.group(1) if m else ""


def languages():
    bar = language_bar(README.read_text(encoding="utf-8"))
    return re.findall(r"\]\(docs/readme/README_([\w-]+)\.md\)", bar)


def resolve(base_file, link):
    target = link.split("#", 1)[0]
    if not target or re.match(r"^[a-z]+:", target):
        return None
    return (base_file.parent / target).resolve()


class ReadmeTranslations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.en = README.read_text(encoding="utf-8")
        cls.codes = languages()

    def test_language_bar_lists_translations(self):
        self.assertGreater(len(self.codes), 0, "README language bar lists no translations")

    def test_every_listed_translation_exists(self):
        for code in self.codes:
            with self.subTest(code=code):
                self.assertTrue((TRANS_DIR / ("README_%s.md" % code)).exists())

    def test_no_unlisted_translation_files(self):
        files = sorted(p.name for p in TRANS_DIR.glob("README_*.md"))
        listed = sorted("README_%s.md" % c for c in self.codes)
        self.assertEqual(files, listed)

    def test_translations_match_english(self):
        en_blocks = strict_blocks(self.en)
        en_head = headings(self.en)
        en_rows = table_rows(self.en)
        en_external = sorted(l for l in links(self.en) if l.startswith("http"))
        en_local_targets = sorted(
            str(r) for r in (resolve(README, l) for l in links(self.en))
            if r is not None and not (r.parent == TRANS_DIR and r.name.startswith("README_"))
        )
        en_anchors = sorted(l[1:] for l in links(self.en) if l.startswith("#"))
        for code in self.codes:
            path = TRANS_DIR / ("README_%s.md" % code)
            if not path.exists():
                continue
            tr = path.read_text(encoding="utf-8")
            with self.subTest(code=code, check="code blocks"):
                self.assertEqual(strict_blocks(tr), en_blocks)
            with self.subTest(code=code, check="heading structure"):
                self.assertEqual(headings(tr), en_head)
            with self.subTest(code=code, check="table rows"):
                self.assertEqual(table_rows(tr), en_rows)
            with self.subTest(code=code, check="external links"):
                self.assertEqual(sorted(l for l in links(tr) if l.startswith("http")), en_external)
            with self.subTest(code=code, check="local links point to the same files"):
                targets = []
                for l in links(tr):
                    r = resolve(path, l)
                    if r is None:
                        continue
                    if r.parent == TRANS_DIR and r.name.startswith("README_"):
                        continue  # language bar
                    if r == README:
                        continue  # link back to English
                    targets.append(str(r))
                self.assertEqual(sorted(targets), en_local_targets)
            with self.subTest(code=code, check="local links resolve"):
                for l in links(tr):
                    r = resolve(path, l)
                    if r is not None:
                        self.assertTrue(r.exists(), "%s: broken link %s" % (code, l))
            with self.subTest(code=code, check="in-page anchors exist"):
                ids = set(ANCHOR_ID.findall(tr))
                for a in en_anchors:
                    self.assertIn(a, ids, "%s: add <a id=\"%s\"></a> before the translated heading" % (code, a))
            with self.subTest(code=code, check="language bar"):
                bar = language_bar(tr)
                self.assertIn("[English](../../README.md)", bar)
                for other in self.codes:
                    if other == code:
                        self.assertNotIn("README_%s.md" % other, bar)
                    else:
                        self.assertIn("(README_%s.md)" % other, bar)


if __name__ == "__main__":
    unittest.main()
