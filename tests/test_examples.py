"""The worked examples must still compute to the verdicts they are published with.

If a rule change flips one, this fails: either the change is wrong, or the example
(and its README) needs updating on purpose.
"""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "kill-or-build" / "scripts"))
import kob  # noqa: E402

EXAMPLES = ROOT / "examples"
EXPECTED = {
    "india-spray-drone-operator-jobs": "SURVIVES",
    "uk-landlord-renters-rights-compliance": "CROWDED",
    "brazil-craft-brewery-batch-and-compliance": "CROWDED",
}


class ExampleTests(unittest.TestCase):
    def test_every_example_is_listed(self):
        found = sorted(p.name for p in (EXAMPLES / "ideas").iterdir() if p.is_dir())
        self.assertEqual(found, sorted(EXPECTED))

    def test_examples_compute_to_their_published_verdicts(self):
        # Work on a copy so the test never rewrites the committed files.
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / "examples"
            shutil.copytree(EXAMPLES, ws)
            for slug, verdict in EXPECTED.items():
                with self.subTest(slug=slug):
                    r = kob.compute(ws / "ideas" / slug, ws)
                    self.assertEqual(r["verdict"], verdict)
                    self.assertFalse(r.get("errors"), r.get("errors"))

    def test_committed_verdict_files_match(self):
        for slug, verdict in EXPECTED.items():
            with self.subTest(slug=slug):
                saved = json.loads((EXAMPLES / "ideas" / slug / "verdict.json").read_text(encoding="utf-8"))
                self.assertEqual(saved["verdict"], verdict)
                self.assertEqual(saved["slug"], slug)


if __name__ == "__main__":
    unittest.main()
