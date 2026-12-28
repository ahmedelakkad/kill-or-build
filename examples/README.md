# Examples

Three real runs of kill-or-build, with every file the agent wrote. They were test runs to check the skill, not business advice. The research is dated 2026-12-20, and the drone run was re-checked on 2026-12-29. Markets move, so check the evidence again before you rely on any of it.

Each agent got one line, `kill-or-build, just run it: <idea>`, and no answers to the intake questions, so the buyer and scope are its best guesses (see each idea's Assumptions).

| Idea | Region and languages | Verdict | Why |
|---|---|---|---|
| [Spray-drone operator job management](ideas/india-spray-drone-operator-jobs/idea.md) | India (English, Hindi) | **CROWDED** | 6 live tools an Indian operator can buy for this, including two Odoo modules, 1 with independent adoption. Next test: 15 calls with operators who tried them. See below |
| [Renters' Rights Act compliance tracker for small landlords](ideas/uk-landlord-renters-rights-compliance/idea.md) | UK (English) | **CROWDED** | 12 live rivals for the same buyer, several free for 1 to 3 properties, 5 with independent adoption (app store ratings, funding). Next test: 15 calls with landlords already using a tracker |
| [Batch tracking and tax paperwork for craft breweries](ideas/brazil-craft-brewery-batch-and-compliance/idea.md) | Brazil (Portuguese, English) | **CROWDED** | 12 live rivals for the same buyer, 10 of them Brazilian, some already issuing the NF-e and MAPA paperwork. No unserved segment found. Next test: ask 10 brewery technicians how they produce the MAPA binder today |

The full ranking is in [LEADERBOARD.md](LEADERBOARD.md).

## What to look at

- **`idea.md`**: the idea, the agent's assumptions and its notes, including the calls it found hard.
- **`evidence.csv`**: every rival, platform, rule and demand signal, each with a link, price and adoption where it found them.
- **`searches.csv`**: every search, in each language, including the ones that failed.
- **`check.json`**: the flags, the wedge (or why there is none), the founder edge, the next test, the premortem and the dissent.
- **`verdict.json`**: what the script computed from those files.

## Why the drone run changed from SURVIVES to CROWDED

Until v0.6.0 the drone idea was SURVIVES, by one rival: 4 counted against a threshold of 5. Two Odoo modules that do the whole job were left `unclear` because they don't market to India. Its own dissent said counting them would cross the line. v0.6.0 settles that question with a lookup instead of a guess: a global tool counts when the buyer can buy and run it from the region, and nothing in it only works elsewhere. Both modules run on Odoo Online, Odoo.sh or on premise, and one vendor is based in India, so they count. The three US tools built around FAA reporting stay `unclear`, with the reason written down. Operators earn about ₹300 to ₹600 an acre and already get free tools, so the next test checks for a step the existing tools leave on paper before anything gets built.

The India and Latin America region packs in [regions/](regions/) were drafted during these runs and are unverified.

## Why two are CROWDED, not KILL

Until v0.5.0 these two were KILL. A crowded market used to kill an idea on its own, which over-reached: 12 rivals prove buyers pay for this, not that there's no room left. Now a crowded market is CROWDED. It's not dead, but it needs an edge the founder can prove, and `next_test` says how to find out cheaply before building. Neither founder profile had an edge on file.

## Run them yourself

```bash
SKILL=~/.agents/skills/kill-or-build      # wherever you installed it
python3 $SKILL/scripts/kob.py board ./examples
```

This recomputes every verdict from the evidence files and rebuilds the leaderboard. The repo's tests do the same, so a rule change that flips one of these verdicts fails CI until someone looks at why.

Got a real PIVOT or SURVIVES run of your own? See [issue #6](https://github.com/ahmedelakkad/kill-or-build/issues/6).
