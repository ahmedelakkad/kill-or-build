# Changelog

Each version is tagged and listed on the [Releases page](https://github.com/ahmedelakkad/kill-or-build/releases). The version number lives in `skills/kill-or-build/SKILL.md`.

## 0.7.0 (2026-12-30)

A crowded market now tells you where the room is. CROWDED used to stop at "buyers already pay for this, run the next test". Now the skill digs into what the rivals' customers still complain about, turns that into new angles, and checks the strongest angles as ideas of their own.

**Pains**
- For every CROWDED or PIVOT idea, the agent searches the rivals' 1 to 3 star reviews, app store comments, forums and "switched from" posts, in every language of the idea's regions. New search layer `pain`, with `pain_searches_per_language` per language (default 2).
- Each complaint is logged as a review row that quotes the customer, with the rival in `company`. The recurring ones go in `check.json` `pains`. A pain heard from customers of two or more rivals is marked `shared`: nobody has solved it.
- Ratings, star averages and "it's expensive" alone are not pains.

**Angles**
- From the pains first, then the other leads in the evidence (demand, failures, empty searches, region gaps), the agent writes 3 to 5 angles in `check.json` `angles`. Each changes one thing: the segment, the buyer, the job, the region or the business model.
- An angle must cite a lead from the idea's own evidence. A new channel alone, "cheaper", "nicer" or "with AI" is not an angle.
- The strongest `angles_to_validate` (default 2) get a full check as ideas of their own. New `kob.py new --pivot-of <idea>` sets `pivot_of`, takes the parent's regions and copies its founder resources, with the reach to the new buyer marked Unknown.
- The parent keeps its label. `verdict.json` lists its pains, each angle with its own verdict, and `best_angle`. The leaderboard shows the angles and the top pain on the parent's row, and each angle as its own row marked "angle of".
- Angles don't get angles of their own.

**Gates**
- A CROWDED or PIVOT idea returns INCOMPLETE until the pain searches ran, the pains are listed (or `no_pains` says none were found), and the strongest angles are checked. With no lead at all, `no_angles` needs the reason and 2+ searches; it isn't accepted while pains are listed.
- Set `angles_to_validate` to 0 to list angles without checking them.

## 0.6.0 (2026-12-29)

Fewer guesses about you, and SURVIVES has to be earned. These changes came from reviewing past runs for things the skill missed, got wrong or assumed.

**Never assume, in either direction**
- Intake asks, for each idea, whether you already reach this buyer. A general profile in `config.json` no longer counts as the answer. A list of ideas or a screenshot gets one set of questions for the whole batch, instead of being treated as "just run it".
- Intake also asks how people buy a physical product (one-off, subscription, rental), and who may hold a licence when that depends on nationality or residency.
- Lines under `## Founder resources` that say `Unknown` or "not stated" put a founder question in `questions_for_user`, even when the rest of the profile is filled in.
- Founder questions can go in `open_questions` with `"cause": "founder"`. They reach you and never block the verdict. Before, they were dropped.
- New verdict notes when `next_test`, `dissent` or `premortem` lean on "your network", "the founder's clients" or "via <agency>/network" without saying the founder reaches this buyer, or claim the founder lacks something the user never said. Writing it as a condition ("if your network includes ...") is fine.
- Next tests may not invent a budget, a price, a skill or a language.

**SURVIVES has to be earned (stricter)**
- A global tool is `same_buyer=yes` when buyers in the region can buy and use it today and nothing in it only works elsewhere. `unclear` now needs the reason in the claim: `countries not stated` or `region gap: <what>`.
- When `unclear` rivals could push a SURVIVES over the threshold, the script returns INCOMPLETE until each is looked up.
- A classification rule can't push out rivals that sell the core job to the same buyer: the part they lack is the wedge. If a SURVIVES would rest on such a rule, the script returns INCOMPLETE until the new `check.json` `not_direct` says why each same-buyer `adjacent` or `indirect` rival isn't direct.
- The India drone example was re-checked: its two Odoo modules can be bought and run from India, so it moved from SURVIVES to CROWDED, with a next test.

**Better evidence**
- `stage=live` now needs activity in the last 12 months. A site that went quiet a year ago is `dead`. Beta and invite-only count as `prelaunch`.
- Press releases, vendor-written review-site overviews, reviews the vendor invited and round-ups written by a rival are `vendor_claim`. `scale` has to be on the page in `url`.
- Classify the whole company, apply the rule the same way to every rival, and never downgrade a rival because a fetch failed.
- Platform features: check both sides of the job (the merchant can switch it on, and the region's buyers can use it), read the feature's verbs, and take "a clear majority" from one market-share source that covers the idea's own countries.
- A platform's own "Limited" or "Unavailable" is an answer (`not_found`, partial), not `not_public`. One question per open question.
- `precedent_failure` needs a venture that died or pivoted. `unreachable_buyer` is confirmed only after the user was asked.
- New guidance for physical and consumer goods: marketplaces as rivals, the origin country's export and foreign-investor rules, the destination's import rules, landed-cost evidence rows, and never swapping the founder's stated model to clear a regulatory flag.
- Before calling a segment unserved, search that segment's own incumbents in the local language and with the buyer's own words.

## 0.5.1 (2026-12-20)

UNKNOWN has to be earned, and the skill asks you instead of guessing.

- Gaps the agent can close itself (rivals seen only in snippets, rivals with no independent proof of customers, a flag resting on one source, missing searches) no longer give UNKNOWN. The script returns INCOMPLETE with a plain-language `todo` list until they're researched.
- New `check.json` `open_questions`: what research couldn't settle, as `ask_user` (only the user knows; the agent asks in one message and waits) or `not_public` (2+ searches tried). UNKNOWN only when every open cause is one of these.
- `verdict.json` gains `open_questions`, `questions_for_user` (including the founder-resources question when those are unknown) and `todo`.
- The leaderboard shows UNKNOWN reasons as plain questions and counts questions waiting for you.
- Installs as a Gemini CLI extension: `gemini extensions install https://github.com/ahmedelakkad/kill-or-build` (new `gemini-extension.json`, version kept in step by `tests/test_release.py`).
- README opens with a short demo of a real example run.

## 0.5.0 (2026-12-20)

Crowded is no longer a kill. Rivals prove people pay for the job; they don't prove there's no room left.

- New verdict **CROWDED**: full coverage, no kill flag, and enough live same-buyer rivals with real adoption. It replaces KILL for ideas that were only killed by `saturated`. Precedence is now KILL > UNKNOWN > PIVOT > CROWDED > SURVIVES.
- KILL now needs a structural blocker: `platform_native`, `dominant_incumbent` (with no wedge), `done_for_you_labour` or `regulatory_blocker`. `saturated` is still computed the same way, but it only makes an idea CROWDED (or PIVOT with a wedge).
- New `next_test` in `check.json`, required for CROWDED and PIVOT: the one cheap test, with a pass mark, that settles whether to build.
- New founder `edge` in `check.json`, proven by evidence rows with the new kind `edge` (a public URL or `file:<path>` for a private document). An evidenced edge ranks the idea first within its verdict on the leaderboard and never changes the label. Weak edges ("cheaper", "uses AI") get a note.
- `verdict.json` gains `crowded`, `market_shape` (`fragmented` or `concentrated`), `edge` and `next_test`.
- A crowded idea with search coverage missing is UNKNOWN; crowding no longer allows an early-exit verdict.
- **Never assume what the founder has.** `idea.md` has a new `## Founder resources` section, filled only from what the user said (chat or `config.json`), or `Unknown (not provided)`. Intake asks for it. The script returns INCOMPLETE while it's empty, rejects a founder edge and any `unreachable_buyer` judgement while it's Unknown, and the leaderboard marks those ideas. Ideas created with older versions need this section added.
- The UK landlord example had judged `unreachable_buyer` with an empty founder profile; it is now `unknown`.
- The two KILL examples (UK landlord compliance, Brazil craft breweries) are now CROWDED, each with a next test.
- Report template, `SKILL.md`, `docs/USAGE.md`, README and all translations updated.

## 0.4.1 (2026-12-20)

- Install as a Claude Code plugin: `/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build`. The repository is now also a one-plugin Claude Code marketplace. See [docs/INSTALL.md](docs/INSTALL.md#claude-code).
- A test keeps the plugin version in step with `SKILL.md`, so plugin users get every release.

## 0.4.0 (2026-12-20)

Four new region packs, each tested with a full kill check before shipping.

- `latam`: Brazil, Mexico, Argentina, Colombia, Chile and Peru, in Portuguese, Spanish and English ([#1](https://github.com/ahmedelakkad/kill-or-build/issues/1)).
- `india`: English, Hindi and Hinglish, with notes on when to add a regional language ([#2](https://github.com/ahmedelakkad/kill-or-build/issues/2)).
- `sea`: Indonesia, the Philippines, Vietnam, Thailand and Malaysia, in six languages ([#3](https://github.com/ahmedelakkad/kill-or-build/issues/3)).
- `africa`: Nigeria, Kenya and South Africa, in English and Swahili. Egypt stays in `mena` ([#4](https://github.com/ahmedelakkad/kill-or-build/issues/4)).
- Every pack lists local tenders, mandates and approved providers, job boards, freelance sites, marketplaces, app stores, payments, funding news, reviews and registries, plus access notes on which sources load and which need a browser.
- New `kob.py edit` command to change an existing row, for example `edit <idea_dir> S4 results_kept=3`. No more hand-editing CSVs.
- `log-search`, `log-evidence` and `edit` now refuse values the verdict would reject (such as layer `competitors` or kind `review`), instead of failing later at verdict time. The SKILL.md example had these wrong; it is fixed.
- The lowest app-store buckets (`1+`, `5+`, `10+`, `50+` downloads or installs) no longer count as adoption.
- The leaderboard says `+N more` when it shortens a platform list, instead of dropping names.
- Cut slugs no longer end on a word like "for" or "and".
- Region discovery now checks where a URL lands and whether the page has real content, not only the status code. The pack template has an Access notes section.
- A review row as a wedge signal means `source_type` `review`; there is no `review` kind. The docs now say so.

## 0.3.5 (2026-12-20)

First tagged release.

- `verdict.json` now has a `direct_rivals` list: one entry per counted rival with its link, price, adoption and the evidence ids used. Price and adoption are taken from any row for the same company when the rival's own row leaves them empty. The report uses this list ([#5](https://github.com/ahmedelakkad/kill-or-build/issues/5)).
- [examples/](examples/README.md): three real runs with every file the agent wrote. One SURVIVES (spray-drone operator jobs, India) and two KILLs (UK landlord compliance, Brazil craft breweries). A test checks that they still compute to the same verdicts.

## 0.3.4

- New `kob.py log-search` and `kob.py log-evidence` commands. They assign ids, reject duplicates and fill in the date.
- Rivals seen only in search snippets don't count until their page is opened. This gives UNKNOWN, not SURVIVES.
- A minimum search for a wedge: complaint searches on the main rivals, a segment demand search and rephrasings. A gap nobody asks for is not a wedge.
- `board` works when several runs share one workspace.

## 0.3.3

- Adoption must come from an independent source (reviews, store ratings, funding news). A vendor's own claims don't count.
- "0 ratings", "none" and "N/A" don't count as adoption.
- A close-call note when rivals with an unclear buyer could flip the verdict.
- Fixes from 4 calibration runs in India, the UK, Brazil and the Gulf.

## 0.3.2

- The skill now leads with what it does (market research, competitors, gaps, ranking). Competitors alone never kill an idea.

## 0.3.1

- Fixed installing through the Hermes skills registry.

## 0.3.0

- Fixes from a fresh end-to-end test run.
- Contributor guide, code of conduct, security policy, and issue and pull request templates.

## 0.2.0

- First public version: market research in the buyer's languages, a sourced evidence log, verdicts computed by a script (KILL, PIVOT, UNKNOWN, SURVIVES), a leaderboard, region packs (global, US, UK and EU, MENA), install and usage guides, and the README in 12 languages.
