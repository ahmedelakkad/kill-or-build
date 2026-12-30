import csv
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "kill-or-build" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import kob  # noqa: E402


def run(argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = kob.main(argv)
    return code, buf.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name) / "lab"
        run(["init", str(self.ws)])
        # Most tests are about other rules: pain searches are switched on only in the tests about them.
        self.set_config(pain_searches_per_language=0)

    def set_config(self, **kw):
        p = self.ws / "config.json"
        c = json.loads(p.read_text())
        c.update(kw)
        p.write_text(json.dumps(c))

    def tearDown(self):
        self.tmp.cleanup()

    def idea(self, title="Test idea", regions="global", buyer="small UK accountancy firms",
             founder="User said in chat: solo developer, no audience, 10 hours a week."):
        run(["new", str(self.ws), "--title", title, "--regions", regions, "--buyer", buyer])
        d = self.ws / "ideas" / kob.slugify(title)
        if founder is not None:
            self.set_founder(d, founder)
        return d

    def set_founder(self, d, text):
        p = d / "idea.md"
        md = p.read_text(encoding="utf-8")
        head, rest = md.split("## Founder resources", 1)
        body, tail = rest.split("## Notes", 1)
        comment = body[body.find("<!--"):body.find("-->") + 3]
        p.write_text(f"{head}## Founder resources\n{comment}\n{text}\n\n## Notes{tail}", encoding="utf-8")

    def add_evidence(self, d, rows):
        with (d / "evidence.csv").open("a", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=kob.EVIDENCE_COLS)
            for r in rows:
                base = {c: "" for c in kob.EVIDENCE_COLS}
                base.update({"checked_on": "2026-12-19", "same_buyer": "yes", "stage": "live"})
                base.update(r)
                w.writerow(base)

    def add_searches(self, d, region, lang, layer="competitor", n=1, status="ok", tool="search", prefix="S"):
        with (d / "searches.csv").open("a", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=kob.SEARCH_COLS)
            for i in range(n):
                w.writerow({"id": f"{prefix}-{region}-{lang}-{layer}-{status}-{tool}-{i}", "region": region,
                            "language": lang, "layer": layer, "query": "q", "tool": tool, "status": status,
                            "results_kept": "1"})

    def cover_global(self, d):
        for layer in kob.GLOBAL_LAYERS:
            self.add_searches(d, "global", "en", layer)

    def cover_region(self, d, region, langs):
        for layer in kob.REGION_LAYERS:
            self.add_searches(d, region, langs[0], layer)
        for lang in langs:
            self.add_searches(d, region, lang, "competitor", n=3, prefix="X")

    def set_check(self, d, flags=None, wedge=None, premortem="", dissent="", keep_unknown=(), next_test="",
                  edge=None, open_questions=None, not_direct=None, pains=None, angles=None, no_angles=True):
        c = json.loads((d / "check.json").read_text())
        for k in c["flags"]:
            if k not in keep_unknown:
                c["flags"][k]["status"] = "not_found"
        for k, v in (flags or {}).items():
            c["flags"][k] = v
        if wedge:
            c["wedge"] = wedge
        if edge:
            c["edge"] = edge
        if not_direct is not None:
            c["not_direct"] = not_direct
        if pains is not None:
            c["pains"] = pains
        if angles is not None:
            c["angles"] = angles
        if no_angles is True and pains is None and angles is None:
            # Fixture default for tests about other rules: the pain searches found nothing to build angles on.
            ids = [r["id"] for r in csv.DictReader(io.StringIO((d / "searches.csv").read_text(encoding="utf-8")))][:2]
            c["no_pains"] = "fixture: no complaints found"
            c["no_angles"] = {"why": "fixture: no leads", "tried": ids}
        elif isinstance(no_angles, dict):
            c["no_angles"] = no_angles
        c["premortem"] = premortem
        c["dissent"] = dissent
        c["next_test"] = next_test
        c["open_questions"] = open_questions or []
        (d / "check.json").write_text(json.dumps(c))

    def assertUnearned(self, r, cause=""):
        """Gaps research could close are INCOMPLETE with a plain to-do, not UNKNOWN."""
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("UNKNOWN is not earned" in e and cause in e for e in r["errors"]), r["errors"])
        self.assertTrue(r["todo"])

    def direct_rows(self, n, scale=True, source_type="third_party"):
        return [{"id": f"E{i}", "kind": "direct", "company": f"Rival {i}", "name": f"Rival {i}",
                 "url": f"https://rival{i}.com/pricing", "source_type": source_type,
                 "scale": "120 reviews 4.5" if scale else ""} for i in range(n)]


class VerdictTests(Base):
    def test_survives_without_touching_saturated(self):
        """Regression: saturation left 'unknown' by the agent must not force UNKNOWN."""
        d = self.idea()
        self.add_evidence(d, self.direct_rows(2))
        self.cover_global(d)
        self.set_check(d, keep_unknown=("saturated",))
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertEqual(r["flags"]["saturated"]["status"], "not_found")

    def test_crowded_market_is_crowded_not_kill(self):
        """Regression (v0.5.0): rivals existing never kills an idea on its own."""
        d = self.idea()
        self.add_evidence(d, self.direct_rows(5))
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("next_test" in e for e in r["errors"]))
        self.set_check(d, next_test="10 calls with buyers who use Rival 0")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "CROWDED")
        self.assertEqual(r["confirmed_kill_flags"], [])
        self.assertTrue(r["crowded"])
        self.assertEqual(r["market_shape"], "fragmented")
        self.assertEqual(r["flags"]["saturated"]["status"], "confirmed")
        self.assertEqual(r["next_test"], "10 calls with buyers who use Rival 0")

    def test_crowded_plus_kill_flag_is_kill_and_shape_concentrated(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(5) + [
            {"id": "D2", "kind": "other", "company": "Rival 0", "url": "https://g2.com/rival0"}])
        self.cover_global(d)
        self.set_check(d, flags={"dominant_incumbent": {"status": "confirmed", "evidence": ["E0", "D2"]}})
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "INCOMPLETE")  # premortem + dissent needed
        self.set_check(d, flags={"dominant_incumbent": {"status": "confirmed", "evidence": ["E0", "D2"]}},
                       premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "KILL")
        self.assertEqual(r["confirmed_kill_flags"], ["dominant_incumbent"])
        self.assertEqual(r["market_shape"], "concentrated")

    def test_crowded_with_missing_coverage_is_unknown(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(5))
        self.add_searches(d, "global", "en", "competitor", n=3)
        self.set_check(d, next_test="t")
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)
        self.assertTrue(any("crowding is not a kill" in n for n in r["notes"]))

    def test_founder_edge_needs_an_edge_row_and_never_changes_the_label(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(5))
        self.cover_global(d)
        self.set_check(d, next_test="t", edge={"claim": "we already sell to these garages", "evidence": ["E0"]})
        r = kob.compute(d, self.ws)
        self.assertEqual((r["verdict"], r["edge"]), ("CROWDED", ""))
        self.assertTrue(any("edge named but not evidenced" in n for n in r["notes"]))
        self.add_evidence(d, [{"id": "F1", "kind": "edge", "company": "Founder", "name": "trade orders",
                               "url": "file:assets/orders-2026.csv", "source_type": "official"}])
        self.set_check(d, next_test="t", edge={"claim": "we already sell to these garages", "evidence": ["F1"]})
        r = kob.compute(d, self.ws)
        self.assertEqual((r["verdict"], r["edge"]), ("CROWDED", "we already sell to these garages"))
        self.assertFalse(r["errors"])

    def test_founder_resources_must_be_recorded(self):
        d = self.idea(founder=None)
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("Founder resources" in e for e in r["errors"]))
        self.assertEqual(r["founder_resources"], "missing")

    def test_unknown_founder_resources_allow_a_verdict_but_no_assumptions(self):
        d = self.idea(founder="Unknown (not provided)")
        self.add_evidence(d, self.direct_rows(5))
        self.cover_global(d)
        self.set_check(d, next_test="t", keep_unknown=("unreachable_buyer",))
        r = kob.compute(d, self.ws)
        self.assertEqual((r["verdict"], r["founder_resources"]), ("CROWDED", "unknown"))
        self.assertTrue(any("founder resources unknown" in n for n in r["notes"]))
        # Judging reach without knowing the founder's channels is an assumption.
        self.set_check(d, next_test="t")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("unreachable_buyer" in e for e in r["errors"]))

    def test_no_edge_when_founder_resources_are_unknown(self):
        d = self.idea(founder="Unknown (not provided)")
        self.add_evidence(d, self.direct_rows(5) + [{"id": "F1", "kind": "edge", "company": "Founder",
                                                     "url": "https://founder.example/customers"}])
        self.cover_global(d)
        self.set_check(d, next_test="t", keep_unknown=("unreachable_buyer",),
                       edge={"claim": "existing customers", "evidence": ["F1"]})
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("no founder edge" in e for e in r["errors"]))

    def test_new_idea_template_has_an_empty_founder_section(self):
        d = self.idea(founder=None)
        self.assertEqual(kob.section_text(d / "idea.md", "Founder resources"), "")
        self.set_founder(d, "Unknown (not provided)")
        self.assertEqual(kob.section_text(d / "idea.md", "Founder resources"), "Unknown (not provided)")

    def test_unknown_must_be_earned_then_ask_user_gives_unknown(self):
        """Regression (v0.5.1): UNKNOWN is only for what research can't settle, and the user gets asked."""
        d = self.idea()
        self.add_evidence(d, [{"id": "P1", "kind": "platform_native", "company": "Meta",
                               "url": "https://business.whatsapp.com/agent", "source_type": "official"}])
        self.cover_global(d)
        self.set_check(d, keep_unknown=("platform_native",))
        r = kob.compute(d, self.ws)
        self.assertUnearned(r, "flag:platform_native")
        q = {"cause": "flag:platform_native", "type": "ask_user",
             "question": "Is your business on WhatsApp Business in Saudi Arabia, and do you see Business Agent there?"}
        self.set_check(d, keep_unknown=("platform_native",), open_questions=[q])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "UNKNOWN")
        self.assertEqual(r["questions_for_user"], [q["question"]])
        self.assertEqual(r["todo"], [])

    def test_not_public_needs_two_searches_tried(self):
        d = self.idea()
        self.cover_global(d)
        q = {"cause": "flag:regulatory_blocker", "type": "not_public", "question": "Is a licence needed?",
             "tried": ["S-global-en-competitor-ok-search-0"]}
        self.set_check(d, keep_unknown=("regulatory_blocker",), open_questions=[q])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("not_public needs 2+" in e for e in r["errors"]))
        q["tried"].append("S-global-en-platform-ok-search-0")
        self.set_check(d, keep_unknown=("regulatory_blocker",), open_questions=[q])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "UNKNOWN")
        self.assertEqual(r["questions_for_user"], [])

    def test_answered_question_must_be_applied(self):
        d = self.idea()
        self.cover_global(d)
        q = {"cause": "flag:regulatory_blocker", "type": "ask_user", "question": "q?", "answer": "no licence"}
        self.set_check(d, keep_unknown=("regulatory_blocker",), open_questions=[q])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("Apply the answer" in e for e in r["errors"]))

    def test_stale_open_question_is_noted_not_counted(self):
        d = self.idea()
        self.cover_global(d)
        self.set_check(d, open_questions=[{"cause": "flag:platform_native", "type": "ask_user", "question": "q?"}])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertTrue(any("no longer matches" in n for n in r["notes"]))

    def test_snippet_rivals_todo_names_them_in_plain_words(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(2) + [
            {"id": f"N{i}", "kind": "direct", "company": f"Snip {i}", "url": f"https://snip{i}.io",
             "claim": "does the job (snippet)"} for i in range(4)])
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertUnearned(r, "flag:saturated")
        self.assertIn("only seen in search snippets", r["todo"][0])
        self.assertIn("Snip 0", r["todo"][0])

    def test_unknown_founder_adds_a_question_for_the_user(self):
        d = self.idea(founder="Unknown (not provided)")
        self.cover_global(d)
        self.set_check(d, keep_unknown=("unreachable_buyer",))
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertEqual(len(r["questions_for_user"]), 1)
        self.assertIn("What do you or your company", r["questions_for_user"][0])

    PARTIAL = ("From config.json: full-stack developer, an agency, a regional network.\n"
               "- Reach to this buyer, budget, team for this idea: Unknown (not provided)")

    def test_partly_known_founder_still_gets_asked_about_this_idea(self):
        """Audit: a general profile filled the founder section, so nobody asked whether they reach the buyer."""
        d = self.idea(founder=self.PARTIAL)
        self.cover_global(d)
        self.set_check(d, keep_unknown=("unreachable_buyer",))
        r = kob.compute(d, self.ws)
        self.assertEqual((r["verdict"], r["founder_resources"]), ("SURVIVES", "known"))
        self.assertEqual(len(r["questions_for_user"]), 1)
        self.assertIn("small UK accountancy firms", r["questions_for_user"][0])

    def test_fully_stated_founder_gets_no_automatic_question(self):
        d = self.idea(founder="User said in chat: 40 accountancy firms already buy our payroll add-on.")
        self.cover_global(d)
        self.set_check(d)
        self.assertEqual(kob.compute(d, self.ws)["questions_for_user"], [])

    def test_founder_open_question_reaches_the_user_and_never_blocks(self):
        """Audit: founder questions in open_questions used to be dropped with a 'remove it' note."""
        d = self.idea(founder=self.PARTIAL)
        self.cover_global(d)
        q = "Does your agency already work with UK accountancy firms, and how many?"
        self.set_check(d, open_questions=[{"cause": "founder", "type": "ask_user", "question": q}])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertEqual(r["questions_for_user"], [q])
        self.assertFalse(any("remove it" in n for n in r["notes"]))
        self.set_check(d, open_questions=[{"cause": "founder", "type": "ask_user", "question": q, "answer": "12"}])
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "INCOMPLETE")
        self.set_check(d, open_questions=[{"cause": "founder:reach", "type": "not_public", "question": q}])
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "INCOMPLETE")

    def test_next_test_leaning_on_unconfirmed_founder_reach_is_noted(self):
        d = self.idea(founder=self.PARTIAL)
        self.add_evidence(d, self.direct_rows(5))
        self.cover_global(d)
        self.set_check(d, next_test="Use your regional network to book 15 calls; build if 5 name the same gap.")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "CROWDED")
        self.assertTrue(any("next_test leans on" in n and "your regional network" in n for n in r["notes"]),
                        r["notes"])
        self.set_check(d, next_test="10 calls with merchants (via Acme/network); build if 4 agree.")
        self.assertTrue(any("via Acme/network" in n for n in kob.compute(d, self.ws)["notes"]))
        # Written as a condition, it's fine.
        self.set_check(d, next_test="If your network includes these firms, call 15 of them; if not, cold-call 15.")
        self.assertFalse(any("leans on" in n for n in kob.compute(d, self.ws)["notes"]))
        # The same sentence is fine when the user said they reach this buyer.
        self.set_founder(d, "User said in chat: our network includes about 30 of these firms.")
        self.set_check(d, next_test="Use your regional network to book 15 calls; build if 5 name the same gap.")
        self.assertFalse(any("leans on" in n for n in kob.compute(d, self.ws)["notes"]))

    def test_dissent_saying_founder_lacks_something_unstated_is_noted(self):
        """Audit: a dissent said 'the founder has no clinic relationships' when the user never said that."""
        d = self.idea(founder=self.PARTIAL)
        self.cover_global(d)
        self.set_check(d, dissent="It may fail because the founder has no clinic relationships.")
        r = kob.compute(d, self.ws)
        self.assertTrue(any("dissent says the founder lacks" in n for n in r["notes"]), r["notes"])
        self.set_check(d, dissent="If the founder has no clinic relationships, reaching parents is slow.")
        self.assertFalse(any("lacks" in n for n in kob.compute(d, self.ws)["notes"]))
        # Fine when the user said they lack it.
        self.set_founder(d, "User said in chat: no licence, no team; ads skills.\n- Budget: Unknown (not provided)")
        self.set_check(d, dissent="The founder has no licence or team, so a bank would win.")
        self.assertFalse(any("lacks" in n for n in kob.compute(d, self.ws)["notes"]))

    def test_not_stated_lines_count_as_gaps(self):
        """Audit: 'No clinic ties stated' became 'the founder has no clinic relationships' in a dissent."""
        d = self.idea(founder="User said in chat: ecommerce and ads skills. No supplier or clinic ties stated.")
        self.cover_global(d)
        self.set_check(d, dissent="It may fail because the founder has no clinic relationships.")
        r = kob.compute(d, self.ws)
        self.assertEqual(len(r["questions_for_user"]), 1)
        self.assertTrue(any("dissent says the founder lacks" in n for n in r["notes"]), r["notes"])

    def test_survives_resting_on_a_narrow_rule_needs_each_rival_explained(self):
        """Audit: 'direct only if it does A and B' left 0 direct rivals while many sold A to the same buyer."""
        d = self.idea()
        near = [{"id": f"A{i}", "kind": "adjacent" if i % 2 else "indirect", "company": f"Near {i}",
                 "url": f"https://near{i}.com"} for i in range(5)]
        self.add_evidence(d, self.direct_rows(1) + near)
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("rests on the classification rule: 5 live" in e and "Near 4" in e for e in r["errors"]),
                        r["errors"])
        # Explaining each one (by company or evidence id) keeps SURVIVES, with a note for the report.
        why = {f"Near {i}": "bookkeeping only, no payroll" for i in range(4)}
        why["A4"] = "agency that does it by hand"
        self.set_check(d, not_direct=why)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertTrue(any("explained as not direct" in n for n in r["notes"]))

    def test_close_call_with_unclear_rivals_must_be_settled(self):
        """Audit: 12 global rivals stayed same_buyer=unclear because they don't market to the region."""
        d = self.idea()
        unclear = [{"id": f"U{i}", "kind": "direct", "company": f"Global {i}", "url": f"https://global{i}.com",
                    "same_buyer": "unclear"} for i in range(3)]
        self.add_evidence(d, self.direct_rows(2) + unclear)
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("same_buyer=unclear" in e and "Global 2" in e for e in r["errors"]), r["errors"])
        # Looked it up and the page doesn't say: SURVIVES stands, with the close-call note.
        self.add_evidence(d, [dict(u, id=f"V{i}", claim="Agent wallets API; countries not stated")
                              for i, u in enumerate(unclear)])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertTrue(any("close call" in n for n in r["notes"]))

    def test_dead_or_other_buyer_neighbours_dont_trigger_the_rule_note(self):
        d = self.idea()
        near = [{"id": f"A{i}", "kind": "adjacent", "company": f"Near {i}", "url": f"https://near{i}.com",
                 "stage": "dead" if i < 2 else "live", "same_buyer": "no" if i == 2 else "yes"} for i in range(6)]
        self.add_evidence(d, near)
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertFalse(any("classification rule" in n for n in r["notes"]))

    def test_weak_edge_is_noted(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(5) + [{"id": "F1", "kind": "edge", "company": "Founder",
                                                     "url": "https://founder.example/case"}])
        self.cover_global(d)
        self.set_check(d, next_test="t", edge={"claim": "cheaper and uses AI", "evidence": ["F1"]})
        r = kob.compute(d, self.ws)
        self.assertTrue(any("weak differentiation" in n for n in r["notes"]))

    def test_file_url_only_allowed_for_edge_rows(self):
        d = self.idea()
        self.add_evidence(d, [{"id": "E1", "kind": "direct", "company": "A", "url": "file:x.pdf"}])
        self.cover_global(d)
        self.set_check(d)
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "INCOMPLETE")

    def test_one_company_counted_once_across_domains(self):
        d = self.idea()
        rows = self.direct_rows(4)
        rows.append({"id": "E9", "kind": "direct", "company": "Rival 0", "name": "Rival 0 on Salla",
                     "url": "https://apps.salla.sa/app/1", "scale": "3 reviews"})
        rows.append({"id": "E10", "kind": "direct", "company": "Other", "name": "Other",
                     "url": "https://apps.salla.sa/app/2", "same_buyer": "unclear",
                     "claim": "Salla app; countries not stated"})
        self.add_evidence(d, rows)
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["direct_same_buyer"], 4)
        self.assertEqual(r["verdict"], "SURVIVES")

    def test_same_marketplace_domain_different_companies_all_count(self):
        d = self.idea()
        rows = [{"id": f"E{i}", "kind": "direct", "company": f"App {i}", "name": f"App {i}",
                 "url": f"https://apps.salla.sa/app/{i}", "scale": "10 reviews"} for i in range(5)]
        self.add_evidence(d, rows)
        self.cover_global(d)
        self.set_check(d, next_test="t")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["direct_same_buyer"], 5)
        self.assertEqual(r["verdict"], "CROWDED")

    def test_prelaunch_rivals_do_not_count(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(3) + [
            {"id": f"P{i}", "kind": "direct", "company": f"Wait {i}", "url": f"https://wait{i}.io",
             "stage": "prelaunch"} for i in range(4)])
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["direct_same_buyer"], 3)
        self.assertEqual(len(r["prelaunch_rivals"]), 4)
        self.assertEqual(r["verdict"], "SURVIVES")

    def test_crowd_without_any_traction_is_unsupported(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(6, scale=False))
        self.cover_global(d)
        self.set_check(d, premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)
        self.assertIn("saturated", r["unsupported_kill_flags"])

    def test_claimed_saturation_below_threshold_is_overridden(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(2))
        self.cover_global(d)
        self.set_check(d, flags={"saturated": {"status": "confirmed", "evidence": ["E0", "E1"]}},
                       premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertTrue(any("set by hand" in n for n in r["notes"]))

    def test_vendor_claimed_adoption_does_not_confirm_saturation(self):
        """Calibration: rivals whose only adoption proof is their own marketing don't make a market saturated."""
        d = self.idea()
        self.add_evidence(d, self.direct_rows(6, source_type="vendor_claim"))
        self.cover_global(d)
        self.set_check(d, premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertNotEqual(r["flags"]["saturated"]["status"], "confirmed")
        self.assertTrue(any("own marketing" in n for n in r["notes"]))

    def test_independent_row_restores_traction_for_a_vendor_claimed_rival(self):
        d = self.idea()
        rows = self.direct_rows(6, source_type="vendor_claim")
        rows.append({"id": "R1", "kind": "direct", "company": "Rival 0", "name": "Rival 0 app",
                     "url": "https://apps.example/rival0", "source_type": "review", "scale": "300 ratings"})
        self.add_evidence(d, rows)
        self.cover_global(d)
        self.set_check(d, premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["flags"]["saturated"]["status"], "confirmed")

    def test_zero_scale_is_not_adoption(self):
        for s in ("0 ratings", "0", "none", "N/A", "zero downloads"):
            self.assertFalse(kob.real_scale({"scale": s}), s)
        for s in ("0.5M users", "136 reviews", "$8M Series A", "10,000+ businesses"):
            self.assertTrue(kob.real_scale({"scale": s}), s)

    def test_close_call_note_once_unclear_rivals_are_looked_up(self):
        d = self.idea()
        rows = self.direct_rows(4)
        rows += [{"id": f"U{i}", "kind": "direct", "company": f"Maybe {i}", "name": f"Maybe {i}",
                  "url": f"https://maybe{i}.com", "same_buyer": "unclear",
                  "claim": "Region gap: reports only for another country's regulator" if i else "Countries not stated"}
                 for i in range(2)]
        self.add_evidence(d, rows)
        self.cover_global(d)
        self.set_check(d, premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertTrue(any("close call" in n for n in r["notes"]))

    def test_snippet_only_rivals_do_not_count(self):
        d = self.idea()
        rows = self.direct_rows(6)
        for r in rows[2:]:
            r["claim"] = "booking app for salons (snippet)"
        self.add_evidence(d, rows)
        self.cover_global(d)
        self.set_check(d, premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["direct_same_buyer"], 2)
        self.assertTrue(any("snippets" in n for n in r["notes"]))
        # Unopened rivals that would reach the threshold mean "not proven yet", never SURVIVES.
        self.assertUnearned(r)
        self.assertEqual(r["flags"]["saturated"]["status"], "unsupported")

    def test_log_commands_append_rows_with_ids(self):
        d = self.idea()
        self.assertEqual(kob.main(["log-search", str(d), "--region", "global", "--language", "en",
                                   "--layer", "competitor", "--tool", "search", "--query", 'say "hi", ok',
                                   "--status", "ok"]), 0)
        self.assertEqual(kob.main(["log-search", str(d), "--region", "global", "--layer", "platform",
                                   "--tool", "fetch", "--status", "failed", "--query", "q2"]), 0)
        self.assertEqual(kob.main(["log-evidence", str(d), "--kind", "direct", "--company", "Acme",
                                   "--url", "https://acme.example", "--same-buyer", "yes"]), 0)
        s = kob.read_csv(d / "searches.csv")
        self.assertEqual([r["id"] for r in s], ["S1", "S2"])
        self.assertEqual(s[0]["query"], 'say "hi", ok')
        e = kob.read_csv(d / "evidence.csv")
        self.assertEqual(e[-1]["id"], "E1")
        self.assertTrue(e[-1]["checked_on"])
        self.assertEqual(e[-1]["same_buyer"], "yes")
        self.assertEqual(kob.main(["log-search", str(d), "--id", "S1", "--layer", "competitor", "--tool", "search",
                                   "--status", "ok", "--query", "dup"]), 1)

    def test_log_rejects_bad_values_when_writing(self):
        d = self.idea()
        before = (d / "searches.csv").read_text(encoding="utf-8")
        out = run(["log-search", str(d), "--region", "global", "--language", "en", "--layer", "competitors",
                   "--tool", "web_search", "--status", "ok", "--query", "q"])
        self.assertEqual(out[0], 1)
        self.assertIn("layer 'competitors'", out[1])
        self.assertIn("tool 'web_search'", out[1])
        self.assertEqual((d / "searches.csv").read_text(encoding="utf-8"), before)
        self.assertEqual(run(["log-evidence", str(d), "--kind", "review", "--company", "A",
                              "--url", "https://a.example"])[0], 1)
        self.assertEqual(run(["log-evidence", str(d), "--kind", "direct", "--company", "A",
                              "--url", "https://a.example", "--same-buyer", "maybe"])[0], 1)

    def test_edit_changes_a_row_and_validates(self):
        d = self.idea()
        kob.main(["log-search", str(d), "--region", "global", "--language", "en", "--layer", "competitor",
                  "--tool", "search", "--status", "ok", "--query", "a, b", "--results-kept", "0"])
        kob.main(["log-evidence", str(d), "--kind", "direct", "--company", "Acme", "--url", "https://a.example",
                  "--same-buyer", "yes", "--claim", 'says "x", y'])
        self.assertEqual(run(["edit", str(d), "S1", "results_kept=3", "status=empty_verified"])[0], 0)
        self.assertEqual(run(["edit", str(d), "E1", "kind=adjacent", "same-buyer=no"])[0], 0)
        s = kob.read_csv(d / "searches.csv")[0]
        e = kob.read_csv(d / "evidence.csv")[0]
        self.assertEqual((s["results_kept"], s["status"], s["query"]), ("3", "empty_verified", "a, b"))
        self.assertEqual((e["kind"], e["same_buyer"], e["claim"]), ("adjacent", "no", 'says "x", y'))
        self.assertEqual(run(["edit", str(d), "E1", "kind=review"])[0], 1)
        self.assertEqual(kob.read_csv(d / "evidence.csv")[0]["kind"], "adjacent")
        self.assertEqual(run(["edit", str(d), "E9", "kind=direct"])[0], 1)
        self.assertEqual(run(["edit", str(d), "E1", "colour=red"])[0], 1)
        self.assertEqual(run(["edit", str(d), "E1", "id=E5"])[0], 1)

    def test_lowest_install_buckets_are_not_adoption(self):
        for scale in ("10+ downloads", "5+ installs (Google Play)", "50+ downloads", "1+ download"):
            self.assertFalse(kob.real_scale({"scale": scale}), scale)
        for scale in ("100+ downloads", "10K+ downloads", "10,000+ installs", "500+ downloads", "124 reviews"):
            self.assertTrue(kob.real_scale({"scale": scale}), scale)

    def test_cut_slug_does_not_end_on_a_filler_word(self):
        slug = kob.slugify("Halal certification paperwork and renewal tracker for small food producers in Indonesia")
        self.assertLessEqual(len(slug), 60)
        self.assertFalse(slug.endswith(("-for", "-and", "-in", "-of", "-the")), slug)
        self.assertEqual(kob.slugify("Short idea for clinics"), "short-idea-for-clinics")

    def test_wedge_turns_crowded_into_pivot(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(6) + [{"id": "W1", "kind": "demand", "name": "gap",
                                                     "url": "https://reviews.example/gap"}])
        self.cover_global(d)
        wedge = {"segment": "Arabic-first clinics", "evidence": ["W1"], "why_unserved": "x"}
        self.set_check(d, wedge=wedge, next_test="t")
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "INCOMPLETE")  # PIVOT needs premortem + dissent
        self.set_check(d, wedge=wedge, premortem="p", dissent="d", next_test="t")
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "PIVOT")

    def test_wedge_can_cite_verified_empty_search(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(6))
        self.cover_global(d)
        self.add_searches(d, "global", "en", "competitor", status="empty_verified", prefix="EMPTY")
        sid = "EMPTY-global-en-competitor-empty_verified-search-0"
        self.set_check(d, wedge={"segment": "s", "evidence": [sid]}, premortem="p", dissent="d", next_test="t")
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "PIVOT")

    def test_wedge_citing_a_competitor_row_is_not_enough(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(6))
        self.cover_global(d)
        self.set_check(d, wedge={"segment": "s", "evidence": ["E0"], "why_unserved": "rivals all serve it"},
                       premortem="p", dissent="d", next_test="t")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "CROWDED")
        self.assertEqual(r["no_wedge_reason"], "rivals all serve it")

    def test_wedge_does_not_rescue_platform_native(self):
        d = self.idea()
        rows = self.direct_rows(6) + [
            {"id": "P1", "kind": "platform_native", "company": "Canva", "name": "Canva Magic",
             "url": "https://canva.com/magic", "source_type": "official"},
            {"id": "P2", "kind": "platform_native", "company": "Canva", "name": "Canva pricing",
             "url": "https://canva.com/pricing", "source_type": "official"},
            {"id": "W1", "kind": "demand", "name": "gap", "url": "https://reviews.example/gap"}]
        self.add_evidence(d, rows)
        self.cover_global(d)
        self.set_check(d, flags={"platform_native": {"status": "confirmed", "evidence": ["P1", "P2"]}},
                       wedge={"segment": "s", "evidence": ["W1"]}, premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "KILL")
        self.assertEqual(r["confirmed_kill_flags"], ["platform_native"])
        self.assertTrue(r["crowded"])
        self.assertEqual(r["platform_native"], ["Canva"])

    def test_platform_rows_without_confirmed_flag_show_as_overlap(self):
        d = self.idea()
        self.add_evidence(d, [{"id": "P1", "kind": "platform_native", "company": "Meta", "name": "Meta lead nurture",
                               "url": "https://facebook.com/business/help/1", "source_type": "official"}])
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertEqual(r["platform_native"], [])
        self.assertEqual(r["platform_overlap"], ["Meta"])

    def test_single_non_official_source_cannot_kill(self):
        d = self.idea()
        self.add_evidence(d, [{"id": "D1", "kind": "direct", "company": "Big Co", "url": "https://blog.example/bigco",
                               "source_type": "news"}])
        self.cover_global(d)
        self.set_check(d, flags={"dominant_incumbent": {"status": "confirmed", "evidence": ["D1"]}},
                       premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)
        self.assertIn("dominant_incumbent", r["unsupported_kill_flags"])

    def test_two_domains_confirm_a_kill(self):
        d = self.idea()
        self.add_evidence(d, [
            {"id": "D1", "kind": "direct", "company": "Big Co", "url": "https://bigco.com"},
            {"id": "D2", "kind": "other", "company": "Big Co", "url": "https://g2.com/bigco"}])
        self.cover_global(d)
        self.set_check(d, flags={"dominant_incumbent": {"status": "confirmed", "evidence": ["D1", "D2"]}},
                       premortem="p", dissent="d")
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "KILL")

    def test_labour_flag_can_cite_the_idea(self):
        d = self.idea()
        self.cover_global(d)
        self.set_check(d, flags={"done_for_you_labour": {"status": "confirmed", "evidence": ["IDEA"]}},
                       premortem="p", dissent="d")
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "KILL")

    def test_failed_searches_and_fetches_do_not_count_as_coverage(self):
        d = self.idea()
        self.add_searches(d, "global", "en", "competitor", n=3, status="failed")
        self.add_searches(d, "global", "en", "competitor", n=3, tool="fetch")
        for layer in ("alternative", "platform", "failure"):
            self.add_searches(d, "global", "en", layer)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)
        self.assertIn("global layer 'competitor'", r["coverage_missing"])
        self.assertEqual(len(r["failed_searches"]), 3)

    def test_every_required_layer_must_run(self):
        d = self.idea()
        self.add_searches(d, "global", "en", "competitor", n=5)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)
        for layer in ("alternative", "platform", "failure"):
            self.assertIn(f"global layer '{layer}'", r["coverage_missing"])

    def test_region_languages_and_layers_must_all_be_covered(self):
        d = self.idea(regions="mena")
        self.cover_global(d)
        self.cover_region(d, "mena", ["en"])
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)
        self.assertTrue(any("mena/ar" in m for m in r["coverage_missing"]))
        self.add_searches(d, "mena", "ar", "competitor", n=3, prefix="AR")
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "SURVIVES")

    def test_unknown_region_needs_a_pack_and_draft_is_noted(self):
        d = self.idea(regions="br")
        self.cover_global(d)
        self.set_check(d)
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "INCOMPLETE")
        (self.ws / "regions" / "br.md").write_text("---\nregion: br\nlanguages: [pt]\nstatus: draft\n---\n# Brazil\n")
        self.cover_region(d, "br", ["pt"])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertTrue(any("draft" in n for n in r["notes"]))

    def test_discovery_queries_do_not_count(self):
        d = self.idea()
        for layer in kob.GLOBAL_LAYERS:
            self.add_searches(d, "global", "en", "discovery" if layer == "competitor" else layer)
        self.set_check(d)
        self.assertIn("global layer 'competitor'", kob.compute(d, self.ws)["coverage_missing"])

    def test_validation_errors(self):
        d = self.idea()
        self.add_evidence(d, [{"id": "R1", "kind": "direct", "url": "https://www.google.com/goto?url=abc"},
                              {"id": "R2", "kind": "direct", "url": "https://x.com", "same_buyer": "maybe"}])
        self.add_searches(d, "global", "en", "sideways")
        self.cover_global(d)
        self.set_check(d, flags={"tarpit": {"status": "confirmed", "evidence": ["NOPE"]}})
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        joined = " ".join(r["errors"])
        for needle in ("redirect URL", "same_buyer 'maybe'", "layer 'sideways'", "NOPE"):
            self.assertIn(needle, joined)

    def test_missing_buyer_is_incomplete(self):
        d = self.idea(title="No buyer idea", buyer="")
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertIn("no buyer", " ".join(r["errors"]))

    def test_unknown_hard_flag_is_not_a_pass(self):
        d = self.idea()
        self.cover_global(d)
        self.set_check(d, flags={"regulatory_blocker": {"status": "unknown", "evidence": []}})
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)
        self.assertEqual(r["unknown_kill_flags"], ["regulatory_blocker"])

    def test_relative_path_reads_workspace_config(self):
        d = self.idea()
        cfg = json.loads((self.ws / "config.json").read_text())
        cfg["timezone"] = "Asia/Dubai"
        cfg["saturation_threshold"] = 2
        (self.ws / "config.json").write_text(json.dumps(cfg))
        self.add_evidence(d, self.direct_rows(2))
        self.cover_global(d)
        self.set_check(d, next_test="t")
        cwd = os.getcwd()
        try:
            os.chdir(d)
            r = kob.compute(".")
        finally:
            os.chdir(cwd)
        self.assertEqual(r["slug"], kob.slugify("Test idea"))
        self.assertEqual(r["verdict"], "CROWDED")  # threshold 2 came from config.json

    def test_idea_language_override_narrows_a_multi_country_pack(self):
        d = self.idea(title="Germany only", regions="uk-eu")
        self.cover_global(d)
        self.cover_region(d, "uk-eu", ["de", "en"])
        self.set_check(d)
        r = kob.compute(d, self.ws)
        self.assertUnearned(r)  # pack also wants fr and es
        self.assertTrue(any("uk-eu/fr" in m for m in r["coverage_missing"]))
        p = d / "idea.md"
        p.write_text(p.read_text().replace("languages: []", "languages: [de, en]"))
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "SURVIVES")
        self.assertTrue(any("set by idea.md" in n for n in r["notes"]))
        self.assertEqual(sorted(k for k in r["coverage"] if k.startswith("global")), ["global/en"])

    def test_early_exit_kill_is_noted(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(1) + [
            {"id": "P1", "kind": "platform_native", "company": "Canva", "url": "https://canva.com/magic",
             "source_type": "official"}])
        self.add_searches(d, "global", "en", "competitor", n=3)
        self.set_check(d, flags={"platform_native": {"status": "confirmed", "evidence": ["P1"]}},
                       premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "KILL")
        self.assertTrue(any("before full search coverage" in n for n in r["notes"]))

    def test_unknown_stage_rivals_are_counted_and_noted(self):
        d = self.idea()
        rows = self.direct_rows(5)
        rows[0]["stage"] = "unknown"
        self.add_evidence(d, rows)
        self.cover_global(d)
        self.set_check(d, premortem="p", dissent="d")
        r = kob.compute(d, self.ws)
        self.assertEqual(r["direct_same_buyer"], 5)
        self.assertTrue(any("stage=unknown" in n for n in r["notes"]))

    def test_check_flag_is_read_only(self):
        d = self.idea()
        self.cover_global(d)
        self.set_check(d)
        code, out = run(["verdict", str(d), "--check"])
        self.assertEqual(code, 0)
        self.assertIn('"verdict": "SURVIVES"', out)
        self.assertFalse((d / "verdict.json").exists())
        self.assertIn("status: candidate", (d / "idea.md").read_text())
        run(["verdict", str(d)])
        self.assertTrue((d / "verdict.json").exists())
        self.assertIn("status: survives", (d / "idea.md").read_text())

    def test_long_slug_cuts_at_a_word_boundary(self):
        s = kob.slugify("An app that lets independent dental clinics in Germany send automated recall reminders")
        self.assertEqual(s, "an-app-that-lets-independent-dental-clinics-in-germany-send")
        self.assertEqual(kob.slugify("Short idea"), "short-idea")
        self.assertEqual(kob.slugify("x" * 80), "x" * 60)

    def test_direct_rivals_pull_price_and_adoption_from_other_rows(self):
        d = self.idea()
        self.add_evidence(d, [
            # A: direct row has no price or scale; both are on other rows for the same company.
            {"id": "E1", "kind": "direct", "company": "Acme", "name": "Acme homepage",
             "url": "https://acme.com", "source_type": "official"},
            {"id": "E2", "kind": "other", "company": "Acme", "name": "Acme pricing",
             "url": "https://acme.com/pricing", "source_type": "official", "price": "$29/mo"},
            {"id": "E3", "kind": "funding", "company": "Acme", "name": "Acme raises seed",
             "url": "https://news.example.com/acme", "source_type": "news", "scale": "$2M seed"},
            # B: adoption only in its own marketing, so it is shown but does not count.
            {"id": "E4", "kind": "direct", "company": "Beta", "name": "Beta",
             "url": "https://beta.io", "source_type": "vendor_claim", "price": "free",
             "scale": "10,000 users"},
            # C: zero adoption is not adoption.
            {"id": "E5", "kind": "direct", "company": "Gamma", "name": "Gamma",
             "url": "https://gamma.app", "source_type": "marketplace", "scale": "0 ratings"},
        ])
        self.cover_global(d)
        self.set_check(d)
        r = kob.compute(d, self.ws)
        rivals = {x["name"]: x for x in r["direct_rivals"]}
        self.assertEqual(list(rivals), ["Acme", "Beta", "Gamma"])
        self.assertEqual(rivals["Acme"], {"name": "Acme", "url": "https://acme.com", "price": "$29/mo",
                                          "scale": "$2M seed", "adoption_counts": True,
                                          "evidence_ids": ["E1", "E2", "E3"]})
        self.assertEqual((rivals["Beta"]["price"], rivals["Beta"]["scale"]), ("free", "10,000 users"))
        self.assertFalse(rivals["Beta"]["adoption_counts"])
        self.assertEqual(rivals["Beta"]["evidence_ids"], ["E4"])
        self.assertEqual((rivals["Gamma"]["scale"], rivals["Gamma"]["adoption_counts"]), ("", False))
        self.assertEqual(r["direct_names"], ["Acme", "Beta", "Gamma"])
        code, out = run(["verdict", str(d), "--workspace", str(self.ws), "--check"])
        self.assertIn('"direct_rivals"', out)
        self.assertIn('"$29/mo"', out)


class BoardTests(Base):
    def test_board_orders_by_tier_then_rivals(self):
        a = self.idea("Alpha")
        self.add_evidence(a, self.direct_rows(1) + [
            {"id": "P1", "kind": "platform_native", "company": "Canva", "url": "https://canva.com/magic",
             "source_type": "official"}])
        self.cover_global(a)
        self.set_check(a, flags={"platform_native": {"status": "confirmed", "evidence": ["P1"]}},
                       premortem="p", dissent="d")
        b = self.idea("Beta")
        self.add_evidence(b, self.direct_rows(2))
        self.cover_global(b)
        self.set_check(b)
        c = self.idea("Gamma")
        self.cover_global(c)
        self.set_check(c)
        code, out = run(["board", str(self.ws)])
        lines = [line for line in out.splitlines() if line.startswith("| ") and "ideas/" in line]
        self.assertEqual([line.split("](")[0].split("[")[1] for line in lines], ["Gamma", "Beta", "Alpha"])
        self.assertTrue((self.ws / "LEADERBOARD.md").exists())
        self.assertTrue((a / "verdict.json").exists())
        self.assertIn("status: kill", (a / "idea.md").read_text())
        self.assertIn("status: survives", (c / "idea.md").read_text())

    def test_board_puts_crowded_between_pivot_and_kill_and_edge_first(self):
        crowded_plain = self.idea("Crowded plain")
        self.add_evidence(crowded_plain, self.direct_rows(5))
        self.cover_global(crowded_plain)
        self.set_check(crowded_plain, next_test="t")
        crowded_edge = self.idea("Crowded with edge")
        self.add_evidence(crowded_edge, self.direct_rows(7) + [
            {"id": "F1", "kind": "edge", "company": "Founder", "url": "file:orders.csv"}])
        self.cover_global(crowded_edge)
        self.set_check(crowded_edge, next_test="landed-cost sheet", edge={"claim": "existing trade buyers",
                                                                          "evidence": ["F1"]})
        code, out = run(["board", str(self.ws)])
        lines = [line for line in out.splitlines() if line.startswith("| ") and "ideas/" in line]
        self.assertEqual([line.split("](")[0].split("[")[1] for line in lines], ["Crowded with edge", "Crowded plain"])
        self.assertIn("**CROWDED**", lines[0])
        self.assertIn("edge: existing trade buyers", lines[0])
        self.assertIn("next test: landed-cost sheet", lines[0])
        self.assertIn("crowded (fragmented)", lines[1])
        self.assertIn("status: crowded", (crowded_plain / "idea.md").read_text())

    def test_board_shows_open_questions_for_unknown(self):
        d = self.idea("Unknown one")
        self.cover_global(d)
        self.set_check(d, keep_unknown=("regulatory_blocker",), open_questions=[
            {"cause": "flag:regulatory_blocker", "type": "ask_user", "question": "Do you hold a lending licence?"}])
        code, out = run(["board", str(self.ws)])
        line = [x for x in out.splitlines() if "Unknown one" in x][0]
        self.assertIn("**UNKNOWN**", line)
        self.assertIn("ask you: Do you hold a lending licence?", line)
        self.assertIn("1 question(s) for you", line)


class PainsAndAnglesTests(Base):
    """A crowded idea digs into what rivals' customers still complain about, turns that into angles,
    and checks the strongest angles as ideas of their own."""

    def crowded(self, title="Crowded idea", founder="User said in chat: solo developer, no audience."):
        d = self.idea(title=title, founder=founder)
        rows = self.direct_rows(6)
        rows += [{"id": "R1", "kind": "direct", "company": "Rival 0", "url": "https://g2.com/rival0/reviews",
                  "source_type": "review", "claim": "'It can't produce the bilingual invoice our clients need'"},
                 {"id": "R2", "kind": "direct", "company": "Rival 1", "url": "https://g2.com/rival1/reviews",
                  "source_type": "review", "claim": "'No bilingual invoices, so we still use Word'"}]
        self.add_evidence(d, rows)
        self.cover_global(d)
        return d

    PAINS = [{"pain": "Can't produce bilingual invoices", "evidence": ["R1", "R2"]}]
    ANGLE = {"angle": "Bilingual invoicing for firms with overseas clients", "change": "segment",
             "buyer": "UK accountancy firms with overseas clients", "evidence": ["R1", "R2"],
             "why": "Customers of two rivals say they still do it in Word"}

    def angle_child(self, parent, title="Bilingual invoicing", verdict_rivals=1):
        code, _ = run(["new", str(self.ws), "--title", title, "--buyer", "UK firms with overseas clients",
                       "--pivot-of", parent.name])
        self.assertEqual(code, 0)
        c = self.ws / "ideas" / kob.slugify(title)
        self.add_evidence(c, self.direct_rows(verdict_rivals))
        self.cover_global(c)
        self.set_check(c)
        return c

    def test_crowded_needs_pain_searches_in_every_language(self):
        self.set_config(pain_searches_per_language=2)
        d = self.crowded()
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=[])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("pains customers still have" in e and "global/en (0/2)" in e for e in r["errors"]),
                        r["errors"])

    def test_crowded_needs_pains_listed_from_complaints(self):
        self.set_config(pain_searches_per_language=2)
        d = self.crowded()
        self.add_searches(d, "global", "en", "pain", n=2)
        self.set_check(d, next_test="15 calls", pains=[], angles=[])
        r = kob.compute(d, self.ws)
        self.assertTrue(any("list the pains" in e for e in r["errors"]), r["errors"])
        # A pain must quote customers: a competitor row is not a complaint.
        self.set_check(d, next_test="15 calls", pains=[{"pain": "Too slow", "evidence": ["E3"]}], angles=[])
        r = kob.compute(d, self.ws)
        self.assertTrue(any("cites no complaint" in e for e in r["errors"]), r["errors"])

    def test_pains_must_become_angles(self):
        d = self.crowded()
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=[],
                       no_angles={"why": "none", "tried": ["S-global-en-competitor-ok-search-0",
                                                           "S-global-en-platform-ok-search-0"]})
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("turn the pains into angles" in e for e in r["errors"]), r["errors"])

    def test_angle_needs_a_lead_a_real_change_and_no_copyable_tweak(self):
        d = self.crowded()
        bad = [{"angle": "Same tool on WhatsApp", "change": "channel", "evidence": ["R1"]},
               {"angle": "Invoices for overseas clients", "change": "segment", "evidence": ["E2"]},
               {"angle": "A cheaper invoicing tool", "change": "model", "evidence": ["R1"]}]
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=bad)
        errs = " | ".join(kob.compute(d, self.ws)["errors"])
        self.assertIn("a new channel alone is not an angle", errs)
        self.assertIn("cites no lead", errs)
        self.assertIn("sounds like cheaper", errs)

    def test_strongest_angles_must_be_checked_as_their_own_ideas(self):
        d = self.crowded()
        second = dict(self.ANGLE, angle="Invoicing for firms billing in euros", change="region")
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=[self.ANGLE, second])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any("validate the 2 strongest angles" in e and "Validated so far: 0" in e
                            for e in r["errors"]), r["errors"])
        a = self.angle_child(d, "Bilingual invoicing")
        b = self.angle_child(d, "Euro invoicing", verdict_rivals=6)
        self.set_check(d, next_test="15 calls", pains=self.PAINS,
                       angles=[dict(self.ANGLE, slug=a.name), dict(second, slug=b.name)])
        b_check = json.loads((b / "check.json").read_text())
        b_check["next_test"] = "10 calls"
        (b / "check.json").write_text(json.dumps(b_check))
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "CROWDED", r["errors"])  # the parent's label never changes
        self.assertEqual({x["slug"]: x["verdict"] for x in r["angles"]}, {a.name: "SURVIVES", b.name: "CROWDED"})
        self.assertEqual(r["best_angle"], a.name)
        self.assertEqual(r["pains"][0]["shared"], True)

    def test_unfinished_angle_blocks_the_parent(self):
        d = self.crowded()
        a = self.angle_child(d)
        (a / "check.json").write_text("{}")
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=[dict(self.ANGLE, slug=a.name)])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "INCOMPLETE")
        self.assertTrue(any(f"angle '{a.name}' isn't finished" in e for e in r["errors"]), r["errors"])

    def test_angle_must_point_back_to_its_parent(self):
        d = self.crowded()
        other = self.idea(title="Unrelated")
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=[dict(self.ANGLE, slug=other.name)])
        r = kob.compute(d, self.ws)
        self.assertTrue(any(f"needs 'pivot_of: {d.name}'" in e for e in r["errors"]), r["errors"])

    def test_an_angle_never_needs_angles_of_its_own(self):
        d = self.crowded()
        c = self.angle_child(d, verdict_rivals=6)
        cc = json.loads((c / "check.json").read_text())
        cc.update(next_test="10 calls", pains=[], angles=[], no_pains="", no_angles={})
        (c / "check.json").write_text(json.dumps(cc))
        r = kob.compute(c, self.ws)
        self.assertEqual(r["verdict"], "CROWDED", r["errors"])
        self.assertEqual(r["pivot_of"], d.name)

    def test_new_angle_copies_founder_resources_but_never_assumes_reach(self):
        d = self.crowded(founder="User said in chat: 40 accountancy firms buy our payroll add-on.")
        c = self.angle_child(d)
        md = (c / "idea.md").read_text()
        self.assertIn(f"pivot_of: {d.name}", md)
        self.assertIn("40 accountancy firms buy our payroll add-on", md)
        self.assertIn("Reach to this angle's buyer (UK firms with overseas clients): Unknown (not provided)", md)
        r = kob.compute(c, self.ws)
        self.assertTrue(any("do you already sell to or know" in q for q in r["questions_for_user"]))
        # Unknown parent stays plain Unknown, so no edge can be judged on the angle either.
        u = self.crowded(title="Unknown founder idea", founder="Unknown (not provided)")
        c2 = self.angle_child(u, title="Angle of unknown")
        self.assertEqual(kob.compute(c2, self.ws)["founder_resources"], "unknown")

    def test_shared_pain_means_two_rivals_customers_not_two_forums(self):
        d = self.crowded()
        self.add_evidence(d, [
            {"id": "F1", "kind": "other", "company": "r/accounting", "url": "https://reddit.com/r/accounting/1",
             "source_type": "review", "claim": "'Rival 0 still can't do bilingual invoices'"},
            {"id": "F2", "kind": "demand", "company": "Upwork", "url": "https://upwork.com/job/1",
             "source_type": "job", "claim": "Hiring someone to make bilingual invoices"}])
        self.set_check(d, next_test="15 calls", angles=[self.ANGLE],
                       pains=[{"pain": "Bilingual invoices", "evidence": ["R1", "F1", "F2"]},
                              {"pain": "Bilingual invoices again", "evidence": ["R1", "R2"]}])
        p = kob.compute(d, self.ws)["pains"]
        self.assertEqual((p[0]["shared"], p[0]["rivals"]), (False, ["Rival 0"]))
        self.assertTrue(p[1]["shared"])

    def test_new_angle_keeps_the_parents_language_override(self):
        d = self.crowded()
        md = (d / "idea.md").read_text().replace("languages: []", "languages: [en]")
        (d / "idea.md").write_text(md)
        run(["new", str(self.ws), "--title", "Lang angle", "--pivot-of", d.name])
        self.assertIn("languages: [en]", (self.ws / "ideas" / "lang-angle" / "idea.md").read_text())
        run(["new", str(self.ws), "--title", "Other region angle", "--pivot-of", d.name, "--regions", "us"])
        self.assertIn("languages: []", (self.ws / "ideas" / "other-region-angle" / "idea.md").read_text())

    def test_new_with_missing_parent_fails_cleanly(self):
        code, out = run(["new", str(self.ws), "--title", "Orphan", "--pivot-of", "no-such-idea"])
        self.assertEqual(code, 2)
        self.assertIn("no idea 'no-such-idea'", out)
        self.assertFalse((self.ws / "ideas" / "orphan").exists())

    def test_angles_to_validate_zero_lists_angles_without_checking(self):
        self.set_config(angles_to_validate=0)
        d = self.crowded()
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=[self.ANGLE])
        r = kob.compute(d, self.ws)
        self.assertEqual(r["verdict"], "CROWDED", r["errors"])
        self.assertTrue(any("not validated" in n for n in r["notes"]))

    def test_survives_needs_no_angles(self):
        d = self.idea()
        self.add_evidence(d, self.direct_rows(2))
        self.cover_global(d)
        self.set_check(d, pains=[], angles=[])
        self.assertEqual(kob.compute(d, self.ws)["verdict"], "SURVIVES")

    def test_board_shows_angles_pain_and_angle_of(self):
        d = self.crowded()
        a = self.angle_child(d)
        self.set_check(d, next_test="15 calls", pains=self.PAINS, angles=[dict(self.ANGLE, slug=a.name)])
        self.set_config(angles_to_validate=1)
        _, out = run(["board", str(self.ws)])
        parent = next(l for l in out.splitlines() if f"ideas/{d.name}/" in l)
        child = next(l for l in out.splitlines() if f"ideas/{a.name}/" in l)
        self.assertIn(f"angles: {a.name} SURVIVES", parent)
        self.assertIn("top pain: Can't produce bilingual invoices", parent)
        self.assertIn(f"angle of {d.name}", child)


if __name__ == "__main__":
    unittest.main()
