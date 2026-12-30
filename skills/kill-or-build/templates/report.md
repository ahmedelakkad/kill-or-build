# Kill check: {{date}}

| Idea | Verdict | Strongest evidence | Wedge / edge | Next test | What would change it |
|---|---|---|---|---|---|
| {{title}} | **{{verdict}}** | [Rival A](url): price, scale · [Rival B](url) · [Platform feature](url) | {{wedge, founder edge, or -}} | {{next_test, or -}} | {{e.g. "a paying segment the rivals ignore", "platform drops the feature"}} |

<!-- Rival name, url, price and scale: copy them from `direct_rivals` in verdict.json. -->

**Coverage:** {{regions/languages searched}}, {{n}} queries, {{n failed}} failed.

**Market shape:** {{fragmented / concentrated / -}}

**Founder resources:** {{what the user said they have, or "Unknown (not provided)". Never write what they lack unless they said so}}

**Same-buyer rivals counted as not direct (SURVIVES only):** {{each entry in `check.json` `not_direct` with its reason, or -}}

**Pains customers still have (CROWDED and PIVOT):** {{from `pains` in verdict.json, shared ones first: the complaint in the customers' words, a link to one quote, and which rivals it's about. Or the `no_pains` reason}}

**Angles (CROWDED and PIVOT):** best angle first.

| Angle | Changes | From pain or lead | Verdict | Rivals | Next test |
|---|---|---|---|---|---|
| {{angle}} | {{segment / buyer / job / region / model}} | {{the pain or lead, linked}} | **{{verdict, or "not checked"}}** | {{direct_same_buyer}} | {{the angle's next_test, or -}} |

<!-- Copy verdicts from `angles` in verdict.json. List unchecked angles too, marked "not checked". -->

**Questions for you:** {{every item in `questions_for_user`, asked directly, or -}}

**Reverse premortem (KILL and PIVOT):** {{the strongest reason we might be wrong}}

**Next:**
- SURVIVES: deep validation and buyer conversations.
- CROWDED: not dead. Buyers already pay for this. Start with the best angle; run its next test (or the idea's) and build only if it passes.
- PIVOT: run the next test, then re-check the narrowed idea.
- UNKNOWN: list each open question in plain words. Ask the user the ones only they can answer, and wait.
- KILL: archive it, with a revisit trigger.

Leaderboard: `LEADERBOARD.md`
