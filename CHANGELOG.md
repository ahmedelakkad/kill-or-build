# Changelog

Each version is tagged and listed on the [Releases page](https://github.com/ahmedelakkad/kill-or-build/releases). The version number lives in `skills/kill-or-build/SKILL.md`.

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
