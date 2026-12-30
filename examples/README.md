# Examples

Three real runs of kill-or-build, with every file the agent wrote. They were test runs to check the skill, not business advice. The research is dated 2026-12-20. The drone run was re-checked on 2026-12-29, and all three got their pains and angles on 2026-12-30. Markets move, so check the evidence again before you rely on any of it.

Each agent got one line, `kill-or-build, just run it: <idea>`, and no answers to the intake questions, so the buyer and scope are its best guesses (see each idea's Assumptions). Founder resources are Unknown in all of them, so nothing about reach, budget or skills was judged.

| Idea | Region and languages | Verdict | Why |
|---|---|---|---|
| [Spray-drone operator job management](ideas/india-spray-drone-operator-jobs/idea.md) | India (English, Hindi) | **CROWDED** | 6 live tools an Indian operator can buy for this, including two Odoo modules, 1 with independent adoption. Best angle: subsidy-claim records for agencies doing state-subsidised spraying (SURVIVES) |
| [Renters' Rights Act compliance tracker for small landlords](ideas/uk-landlord-renters-rights-compliance/idea.md) | UK (English) | **CROWDED** | 12 live rivals for the same buyer, several free for 1 to 3 properties, 5 with independent adoption. Best angle: a white-label tracker for landlord associations, deposit schemes and insurers (SURVIVES, but the biggest ones built their own) |
| [Batch tracking and tax paperwork for craft breweries](ideas/brazil-craft-brewery-batch-and-compliance/idea.md) | Brazil (Portuguese, English) | **CROWDED** | 12 live rivals for the same buyer, 10 of them Brazilian, some already issuing the NF-e and MAPA paperwork. Best angle: contract-production records for breweries that brew for "cigano" brands (SURVIVES) |

The full ranking, angles included, is in [LEADERBOARD.md](LEADERBOARD.md).

## Pains and angles: what's left in a crowded market

From v0.7.0, a CROWDED idea doesn't stop at "buyers already pay for this". The agent reads what the rivals' customers still complain about, turns those complaints into angles, and checks the two strongest as ideas of their own. Each angle has its own folder here, with `pivot_of` pointing back at the crowded idea.

| Crowded idea | Pain customers still have (quote) | Angle checked | Verdict |
|---|---|---|---|
| Spray-drone jobs, India | Subsidised jobs need proof for every field, and the state's share comes late: "spending from our own pockets" | [Subsidy-claim and acreage-proof records for scheme agencies](ideas/subsidy-claim-and-acreage-proof-records-for-agencies-doing/idea.md) | **SURVIVES**, 0 rivals. The buyer pool may be tiny: Bihar routes scheme spraying through 4 tendered agencies |
| | Farmers want a check of agencies' flight logs | [Flight-log verification for state agriculture departments](ideas/flight-log-and-field-verification-of-subsidised-drone/idea.md) | **SURVIVES**, 1 rival |
| Landlord compliance, UK | Documents are hard to find and fix: "Documents don't seem to be organised into any order other than when they were uploaded" | [Proof-of-service and evidence record](ideas/proof-of-service-and-evidence-record-for-small-landlords/idea.md) | **CROWDED**, 12 rivals. The pain is real, but plenty of tools already sell the fix |
| | Too expensive for 2 to 3 properties | [White-label tracker for associations, deposit schemes and insurers](ideas/white-label-landlord-compliance-tracker-for-landlord/idea.md) | **SURVIVES**, 0 rivals. The biggest buyers built their own, and white-label tools for letting agents are one sale away |
| Craft breweries, Brazil | A new brand can't easily find a licensed plant that takes a small run: "qual a litragem mínima" | [Contract-production records for host breweries](ideas/contract-production-records-for-brazilian-host-breweries/idea.md) | **SURVIVES**, 2 rivals. Might be a feature, not a product |
| | Same | [Marketplace matching cigano brands with licensed plants](ideas/marketplace-matching-cigano-beer-brands-with-mapa-licensed/idea.md) | **SURVIVES**, 0 rivals, but a tarpit and a past failure (BrewBroker closed in 2025), so it ranks second |

Two things to notice:
- **A SURVIVES angle is a lead, not a green light.** It means nothing killed it. Each one comes with a next test, and most of their dissents say the buyer pool may be small. The script doesn't measure market size, so the dissent has to.
- **Some pains lead nowhere.** The UK proof-of-service angle came from a real complaint, and still came back CROWDED. That's the check doing its job.

In the drone run, no written complaints were found about the counted rivals themselves (they have almost no reviews), so its pains come from farmers, operators and forums. None is marked `shared`, which means customers of two or more rivals said it.

## What to look at

- **`idea.md`**: the idea, the agent's assumptions and its notes, including the calls it found hard.
- **`evidence.csv`**: every rival, platform, rule, complaint and demand signal, each with a link, price and adoption where it found them.
- **`searches.csv`**: every search, in each language, including the ones that failed. Searches for complaints have the layer `pain`.
- **`check.json`**: the flags, the wedge (or why there is none), the founder edge, the next test, the pains, the angles, the premortem and the dissent.
- **`verdict.json`**: what the script computed from those files, including each angle's verdict and `best_angle`.

## Why the drone run changed from SURVIVES to CROWDED

Until v0.6.0 the drone idea was SURVIVES, by one rival: 4 counted against a threshold of 5. Two Odoo modules that do the whole job were left `unclear` because they don't market to India. Its own dissent said counting them would cross the line. v0.6.0 settles that question with a lookup instead of a guess: a global tool counts when the buyer can buy and run it from the region, and nothing in it only works elsewhere. Both modules run on Odoo Online, Odoo.sh or on premise, and one vendor is based in India, so they count. The three US tools built around FAA reporting stay `unclear`, with the reason written down.

The India and Latin America region packs in [regions/](regions/) were drafted during these runs and are unverified.

## Why they are CROWDED, not KILL

Until v0.5.0 two of these were KILL. A crowded market used to kill an idea on its own, which over-reached: 12 rivals prove buyers pay for this, not that there's no room left. Now a crowded market is CROWDED. It's not dead, but it needs an edge the founder can prove or a better angle, and the angles above show where to look.

## Run them yourself

```bash
SKILL=~/.agents/skills/kill-or-build      # wherever you installed it
python3 $SKILL/scripts/kob.py board ./examples
```

This recomputes every verdict from the evidence files and rebuilds the leaderboard. The repo's tests do the same, so a rule change that flips one of these verdicts fails CI until someone looks at why.

Got a real PIVOT or SURVIVES run of your own? See [issue #6](https://github.com/ahmedelakkad/kill-or-build/issues/6).
