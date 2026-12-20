# Changelog

Each version is tagged and listed on the [Releases page](https://github.com/ahmedelakkad/kill-or-build/releases). The version number lives in `skills/kill-or-build/SKILL.md`.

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
