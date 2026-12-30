# Usage guide

- [Quick start](#quick-start)
- [What happens during a check](#what-happens-during-a-check)
- [Things you can ask](#things-you-can-ask)
- [Reading the result](#reading-the-result)
- [The leaderboard](#the-leaderboard)
- [Configuration](#configuration)
- [Regions](#regions)
- [Running the script yourself](#running-the-script-yourself)
- [File formats](#file-formats)
- [Habits that keep verdicts honest](#habits-that-keep-verdicts-honest)
- [FAQ](#faq)

## Quick start

Once the skill is [installed](INSTALL.md), open your agent in the folder where you want to keep your ideas and type:

```text
kill-or-build: invoice chasing for UK freelancers
```

On the first run the agent creates a workspace called `./ideas-lab` with a `config.json`. If it doesn't know your default region yet, it asks once. After that, each idea goes through intake, search, verdict and leaderboard.

Plain language works too:

```text
Is anyone already doing a shift scheduling app for independent cafés in the US?
Should I build a Spanish-language booking tool for dental clinics in Mexico?
```

## What happens during a check

| Step | What the agent does | What you see |
|---|---|---|
| 1. Intake | Works out the buyer (who pays), the job, the regions, for combo ideas which part is the core, for physical products how people buy (one-off, subscription, rental), and what you or your company have for this idea, including whether you already reach this buyer. If any of these is unclear, it asks up to 5 questions in one message. A list of ideas gets one set of questions for the whole batch | Questions, or a one-line reading: "Checking: chasing unpaid invoices for UK freelancers in global, uk-eu" |
| 2. Region packs | Loads `global` plus a pack for each region. For a region with no pack, it drafts one first | Nothing, or a note that a draft pack was created |
| 3. Probe | Runs one test search. If search is broken, it stops and tells you instead of guessing | Nothing, unless search fails |
| 4. Sweep | Runs the query matrix: every required layer, in every language of every region. It logs each search and records each relevant rival, platform feature, failure, regulation and funding round with its URL | Progress messages |
| 5. Judge | Sets each kill flag to confirmed, not found or unknown, citing evidence ids. Looks for an unserved segment (the wedge) and your proven edge. Names the next test for crowded ideas. Writes a reverse premortem and a dissent | Nothing |
| 6. Pains and angles (crowded ideas) | Reads the rivals' worst reviews, app store comments and forum posts in every language, lists the complaints customers still have, turns them into 3 to 5 angles (a narrower segment, a different buyer, the unsolved job next door, another region, a different way to buy), and checks the 2 strongest as ideas of their own | Progress messages, then the angles in the report |
| 7. Compute | Runs `kob.py verdict`. If it returns INCOMPLETE, the agent fixes the files and runs it again | The report |
| 8. Rank | Runs `kob.py board` to rebuild `LEADERBOARD.md` | Leaderboard updated |

**Answer the intake questions properly.** A wrong reading wastes the whole run. "AI agents" can mean chatbots, human support staff or sales reps, and each of those has a completely different set of competitors. If you don't care, say "just run it" and the agent goes with its best guesses for those. Either way, they get written under `## Assumptions` in `idea.md`.

**It never guesses what you have.** Your skills, team, budget, customers, supply, audience, licences, and whether you own or work with a company it finds, come only from you (in chat or `config.json`). A general profile in `config.json` doesn't answer "do you already sell to these buyers?" for a new idea, so it asks that per idea. If you skip the question, it writes `Unknown (not provided)` under `## Founder resources`, judges nothing that depends on it (no edge, no reach), marks the idea `founder resources unknown` on the leaderboard, and asks again in the report. It won't guess in the other direction either: "you'd need a network you don't have" is a guess too, and the verdict notes flag a next test or dissent that leans on your network, or says you lack something, when you never said so.

**Your resources matter most in a crowded market.** If you have proof (existing customers, orders, supply, an audience, a partner), it gets logged as an `edge` evidence row. An evidenced edge ranks the idea higher and shapes the next test. It never changes the verdict label, and "cheaper" or "uses AI" doesn't count.

## Things you can ask

| You want to | Say |
|---|---|
| Check one idea | `kill-or-build: <idea>` |
| Check several ideas | `kill-or-build these: 1) ... 2) ... 3) ...`. Intake questions for all of them come in one message, then they all run without stopping |
| Pick regions | `... in Brazil and Mexico`, `... US only`, `... global` |
| Skip the questions | `... just run it` |
| See the ranking | `show the idea leaderboard` |
| Re-check old results | `re-check stale ideas`, or `re-check <idea>` |
| Follow up a PIVOT | `kill-or-build the wedge from <idea>`. The narrower idea gets its own folder, with `pivot_of: <original slug>` |
| Check another angle | `check the third angle from <idea>`. Crowded ideas list 3 to 5 angles and check the 2 strongest by themselves; this checks one more the same way |
| Understand a verdict | `why did <idea> get KILL? show the evidence` |
| Add your edge to a CROWDED idea | `<idea> is crowded, but I already have <customers / supply / audience>: here's the proof`. The agent logs it as an `edge` row and re-runs the verdict |

Other uses, such as competitor maps, market entry, pre-build feature checks and pricing research, are listed in the README under [Also useful for](../README.md#also-useful-for).

## Reading the result

The chat report is a short table:

| Field | What it tells you |
|---|---|
| Verdict | KILL, PIVOT, CROWDED, UNKNOWN, SURVIVES or INCOMPLETE, computed by the script |
| Strongest evidence | The 3 pieces of evidence that drove the verdict: named rivals with links, prices and adoption |
| Wedge / edge | The unserved segment, if one is evidenced, otherwise why there isn't one, plus your evidenced edge if any |
| Next test | For CROWDED and PIVOT: the one cheap test, with a pass mark, to run before building |
| Pains and angles | For CROWDED and PIVOT, below the table: what the rivals' customers still complain about (with quotes and links), and each angle with its own verdict and next test, best first |
| What would change it | For example "a paying segment the rivals ignore" or "the platform drops the feature" |

Below the table are the coverage line (regions, languages, number of searches, failures) and, for kills, the reverse premortem.

### Verdicts and what to do next

| Verdict | It means | Do this |
|---|---|---|
| **KILL** | A hard flag is confirmed with sources: it's already in a platform the buyer uses, there's a dominant incumbent, it's done-for-you labour, or there's a regulatory blocker. A crowded market alone is never a KILL | Archive it. Write down what would make you look again, such as a platform dropping the feature or a new regulation |
| **PIVOT** | It's crowded or owned by a dominant incumbent, and one segment is evidenced as unserved | Run the next test, then check the narrower idea |
| **CROWDED** | Every required search ran, nothing killed it, and enough live rivals with real customers sell the same job to the same buyer. `market_shape: fragmented` means no single player owns it | Not dead: demand is proven. Start with the best angle in the report: it comes from a pain customers still have, and it was checked on its own. Then run its next test (or the idea's). It checks whether you have a reason to win, such as buyers who'd switch, a cost or supply edge, or a channel the rivals don't have |
| **UNKNOWN** | Something that decides the verdict can't be settled by research: only you know it, or it isn't public | Answer the questions it asks you (also in `questions_for_user`). Each `not_public` question says what's missing and how you could find out. UNKNOWN is not a pass |
| **SURVIVES** | Every required search ran and nothing killed it | Move on to deeper validation: talk to buyers, look for proof they pay for the job today. SURVIVES is not a "go" |
| **INCOMPLETE** | The files have errors (a bad value, a redirect URL, a missing premortem, missing coverage data) | The agent should fix these itself. If it hands you an INCOMPLETE, ask it to finish |

When two rules collide, the stronger verdict wins, in this order: KILL > UNKNOWN > PIVOT > CROWDED > SURVIVES.

### Why crowded isn't a kill

Rivals prove people pay for the job. They don't prove there's no room left. Seven parts shops or twelve landlord apps in a big, split market is normal, and plenty of businesses win by doing the same job better for a buyer they can reach. So the script only says KILL when something structural blocks you, and treats crowding as a question: what's your edge, and what's the cheapest way to test it?

A crowded market also tells you where to look. Its customers leave reviews, and the 1 to 3 star ones say what the rivals still get wrong. So for every CROWDED or PIVOT idea the agent has to:

- search for those complaints in every language (`pain_searches_per_language`, default 2 per language) and log each one with a quote and a link;
- list the ones that keep coming up as `pains`. A pain heard from customers of two or more rivals is marked `shared`: nobody has solved it yet;
- turn them into 3 to 5 angles. Each changes one thing: a narrower segment, a different buyer, the unsolved job next door, another region, or a different way to buy. A new channel, "cheaper" or "with AI" isn't an angle, because rivals copy those;
- check the strongest `angles_to_validate` (default 2) as ideas of their own, with the full search. They show on the leaderboard marked "angle of".

The crowded idea keeps its CROWDED label. The report lists each angle with its own verdict, so you can see straight away whether one of them has room.

### Why crowding is strict

`saturated` is never typed by the agent. The script counts it from `evidence.csv`:

- Only rows with `kind=direct`, `same_buyer=yes` and `stage=live` count. Live means people can buy it now and the business shows activity in the last 12 months; a shop that went quiet a year ago is `dead`.
- A global tool counts as `same_buyer=yes` when buyers in your region can buy and use it today and nothing in it only works elsewhere, even if it doesn't market to your region.
- Each company counts once, so one vendor on three marketplaces is one rival.
- Prelaunch pages (waitlists, "coming soon", invite-only betas) don't count.
- You need at least `saturation_threshold` rivals (default 5), and at least `min_traction_rivals` of them (default 1) must show real adoption in `scale`, such as reviews, funding or customer counts. That proof has to come from someone other than the vendor: a customer count on the vendor's own site, a press release or reviews the vendor invited don't count, and neither does "0 ratings".
- If rivals marked `same_buyer=unclear` could tip a SURVIVES over the threshold, the agent has to look each one up (supported countries, terms, shipping) before it can report. Each stays `unclear` only with the reason written down: `countries not stated`, or a `region gap` such as reports built for another country's regulator.
- A rule like "a rival only counts if it does A and B" can't make an idea survive by definition. Rivals that sell the core job to the same buyer are direct, and the part they lack is your wedge. If enough of them were left out to reach the threshold, the agent has to say in `check.json` `not_direct` why each one isn't a direct rival.
- A rival you only saw in a search snippet (`(snippet)` in its claim) doesn't count until its page is opened. If those unopened rivals would reach the threshold, the agent has to open their pages before it can report.

Twenty landing pages with no customers don't make a market CROWDED. The agent has to look for real proof of customers first.

### UNKNOWN has to be earned

Gaps the agent could close itself (unopened rival pages, missing reviews, missing searches) are never UNKNOWN. The script lists them as a plain to-do (`todo`) and refuses to finish until they're done. What's left goes into `check.json` `open_questions`:

- **`ask_user`**: only you know it, such as which platform you sell on, whether you hold a licence, or who your customers are. The agent asks you in one message and waits. Your answer goes into the evidence and the verdict is computed again.
- **`not_public`**: the agent searched at least twice and the answer isn't online. For example, Meta hasn't said which countries a feature covers.

UNKNOWN only appears when every open question is one of these, and the report spells each one out in plain words.

## The leaderboard

`LEADERBOARD.md` is rebuilt from the files every time, so it can't drift from the evidence.

| Column | Meaning |
|---|---|
| Verdict | The computed verdict |
| Regions | Where it was checked |
| Direct rivals (same buyer) | Count, plus the first few names |
| Already in a platform | Platforms shipping it natively. `partial:` means a platform covers part of the job, or only in some countries |
| Warnings | Confirmed soft flags (`tarpit`, `platform_dependency`, ...), plus a note when a draft region pack was used |
| Why / wedge | The kill flags, `crowded (fragmented)` or `(concentrated)`, your edge, each checked angle with its verdict, the top pain customers still have, the next test and the wedge. An angle's own row starts with `angle of <idea>`; the open questions for UNKNOWN; or the errors for INCOMPLETE |
| Checked | Date of the latest evidence, marked `⚠ stale` after `stale_days` |

Ideas are sorted SURVIVES first, then PIVOT, CROWDED, UNKNOWN, KILL and INCOMPLETE. Within each group, ideas with an evidenced founder edge come first, then fewer direct rivals, then fewer warnings. Your best candidates are always at the top.

## Configuration

`ideas-lab/config.json`, created on the first run:

```json
{
  "default_regions": ["global"],
  "saturation_threshold": 5,
  "min_traction_rivals": 1,
  "min_queries_per_language": 3,
  "stale_days": 30,
  "timezone": "",
  "angles_to_validate": 2,
  "pain_searches_per_language": 2,
  "founder": {
    "skills": [],
    "assets": [],
    "rules": ["Products, not done-for-you client labour"]
  }
}
```

| Key | What it does |
|---|---|
| `default_regions` | Regions used when you don't name any, for example `["us"]` or `["mena", "uk-eu"]`. `global` is always added |
| `saturation_threshold` | Live, same-buyer direct rivals needed to confirm `saturated` |
| `min_traction_rivals` | How many of those must show adoption |
| `min_queries_per_language` | Minimum searches per region and language before coverage counts |
| `stale_days` | Evidence older than this is flagged stale on the leaderboard |
| `angles_to_validate` | How many of a crowded idea's angles get a full check of their own (default 2). `0` lists the angles without checking them |
| `pain_searches_per_language` | Searches for customer complaints about the rivals, per region and language, for a crowded idea (default 2) |
| `timezone` | Your IANA zone, such as `Europe/Berlin`, so dates match your calendar. Needs Python 3.9+ |
| `founder.skills` | What you can build or sell yourself |
| `founder.assets` | Audience, existing products, client base. Only what you put here counts; the agent never fills it in for you. Used in the dissent, to judge `unreachable_buyer`, and as a source for the founder edge (which still needs an `edge` evidence row). It never softens a verdict |
| `founder.rules` | Your own hard lines. The default rule drives the `done_for_you_labour` flag |

Raising `saturation_threshold` makes CROWDED rarer, and lowering it makes it more common. Change it before a batch, not halfway through, so the ideas stay comparable.

## Regions

Name regions in plain words ("in Germany and France") or by pack code. Shipped packs:

| Code | Covers | Languages |
|---|---|---|
| `global` | Always on | en |
| `us` | United States | en |
| `uk-eu` | UK, Germany, France, Spain, Italy, Netherlands, Ireland, Sweden, Poland | en, de, fr, es |
| `mena` | UAE, Saudi Arabia, Qatar, Kuwait, Bahrain, Oman, Egypt, Jordan | en, ar |
| `latam` | Brazil, Mexico, Argentina, Colombia, Chile, Peru | pt, es, en |
| `india` | India | en, hi, hi-latn (Hinglish); add regional languages per idea |
| `sea` | Indonesia, Philippines, Vietnam, Thailand, Malaysia | en, id, vi, th, ms, tl |
| `africa` | Nigeria, Kenya, South Africa (Ghana as notes; Egypt is in `mena`) | en, sw |

**A region with no pack.** The agent follows `references/regions/discovery.md`. It finds the languages buyers search in, including romanised scripts such as `ur-latn` or `ar-latn`. It finds one working local source for each evidence type: tenders, job boards, freelance sites, marketplaces, funding news, reviews and registries. It checks that each URL loads, then saves a draft to `ideas-lab/regions/<code>.md`. This takes about 10 minutes the first time and nothing after that. Verdicts that use a draft pack carry a "draft region pack" warning until you mark the pack `status: verified`.

**Writing your own pack.** Copy `references/regions/_template.md` into `ideas-lab/regions/<code>.md` and fill it in. A workspace pack takes priority over a shipped pack with the same code. That lets you tailor a shipped region without editing the skill, for example adding Spanish searches to `us`.

**One country inside a multi-country pack.** For an idea that only targets Germany, you don't need French and Spanish searches from `uk-eu`. Add `languages: [de, en]` to the idea's `idea.md` frontmatter and the script checks coverage for just those languages. The list replaces the pack's list, so to add a language (for example Tamil for a Chennai-only idea in `india`) list every language you want: `languages: [en, ta]`. The verdict notes the override so a reviewer can see it.

## Running the script yourself

`kob.py` needs only the standard library. The agent normally runs it, but you can run it too, for example to recompute after editing evidence by hand.

```bash
SKILL=~/.agents/skills/kill-or-build          # wherever you installed it

python3 $SKILL/scripts/kob.py init ./ideas-lab
python3 $SKILL/scripts/kob.py new ./ideas-lab --title "Invoice chasing for UK freelancers" \
        --regions uk-eu --buyer "UK freelancers"
python3 $SKILL/scripts/kob.py verdict ./ideas-lab/ideas/invoice-chasing-for-uk-freelancers
python3 $SKILL/scripts/kob.py board ./ideas-lab
```

| Command | Does |
|---|---|
| `init <workspace>` | Creates `ideas/`, `regions/` and a default `config.json`. Safe to run again |
| `new <workspace> --title T [--regions a,b] [--buyer B] [--slug S] [--pivot-of P]` | Creates an idea folder from the templates. `global` is always included. `--pivot-of` makes it an angle of idea `P`: it sets `pivot_of`, takes `P`'s regions unless you pass `--regions`, and copies `P`'s founder resources with the reach to the new buyer marked Unknown |
| `log-search <idea_dir> --region R --language L --layer X --query Q --tool T --status S [--results-kept N]` | Appends one row to `searches.csv` and assigns the next `S` id |
| `log-evidence <idea_dir> --kind K --company C --url U [--same-buyer ...] [--scale ...]` | Appends one row to `evidence.csv`, assigns the next `E` id and fills `checked_on` |
| `edit <idea_dir> <id> field=value [field=value ...]` | Changes an existing row, for example `edit <idea_dir> S4 results_kept=3` or `edit <idea_dir> E6 kind=adjacent same_buyer=no`. The `S`/`E` prefix picks the file |
| `verdict <idea_dir> [--workspace W] [--check]` | Computes the verdict, writes `verdict.json`, sets `status:` in `idea.md` and prints a summary. Exits with code 2 on INCOMPLETE. With `--check` it only prints, so it's safe to run mid-research |
| `board <workspace>` | Recomputes every idea and writes `LEADERBOARD.md` |

A freshly created idea with no research gives `INCOMPLETE`, with a plain to-do for every missing search and undecided flag:

```text
"verdict": "INCOMPLETE",
"todo": ["searches are missing for global/en (0/3 queries): run them", "platform_native is undecided: ...", ...]
```

That's the script working as intended: no evidence, no verdict.

## File formats

Full rules are in `skills/kill-or-build/references/evidence-rules.md` and `kill-check.md`. In short:

**`searches.csv`**: `id, region, language, layer, query, tool, status, results_kept`

- `layer` is one of `competitor`, `alternative`, `workaround`, `platform`, `marketplace`, `funding`, `failure`, `regulatory`, `demand`, `pain` or `discovery`.
- `tool` is `search` or `fetch`. Only searches count toward coverage.
- `status` is `ok`, `empty_verified`, `failed` or `blocked`. Failed and blocked searches count as nothing.

Required layers:

| Region | Layers |
|---|---|
| `global` | competitor, alternative, platform, failure |
| every other region | competitor, alternative, workaround, marketplace, funding, regulatory |

**`evidence.csv`**: `id, kind, company, name, url, region, same_buyer, stage, source_type, claim, price, scale, checked_on, query_id`

- `kind` is one of `direct`, `indirect`, `adjacent`, `diy`, `platform_native`, `failure`, `regulatory`, `demand`, `funding` or `other`.
- `same_buyer` is `yes`, `no` or `unclear`. `stage` is `live`, `prelaunch`, `dead` or `unknown`. An `unknown` stage counts as live, and the verdict notes list those rivals so you can check them.
- `url` must be the real page, never a search engine redirect.

**`check.json`** holds the ten flags (`status` + `evidence` ids + `note`), the `wedge` (segment, evidence, why_unserved), `classification_rule`, `not_direct` (why same-buyer rivals classed adjacent or indirect aren't direct, when the verdict depends on it), `open_questions` (including `"cause": "founder"` questions, which go to you but never block the verdict), `pains` and `no_pains` (complaints customers still have, citing the review rows that quote them), `angles` and `no_angles` (each angle's change, evidence and the `slug` of its own idea folder), `premortem` and `dissent`. A wedge only counts if it cites a gap signal: a search marked `empty_verified`, a `demand` row, or a `review` row that quotes the specific complaint.

**`verdict.json`** is the script's output. Don't edit it, because the next run overwrites it. Its `direct_rivals` list has one entry per counted rival: `name`, `url`, `price`, `scale`, `adoption_counts` (whether its adoption came from an independent source) and the `evidence_ids` used. Price and adoption are taken from any row for the same company when the rival's own row leaves them empty.

## Habits that keep verdicts honest

- **Keep tests out of your real workspace.** To try the skill, use `./ideas-lab-tests`. Test verdicts mixed into your real leaderboard get read as real decisions later.
- **Don't argue the verdict in chat.** If you think it's wrong, add the evidence (a rival that's actually dead, a buyer that's actually different) and run `verdict` again. A verdict in chat that differs from `verdict.json` is a bug.
- **Spot-check three URLs** on any verdict you're about to act on. Agents occasionally misread a page.
- **Re-check before acting** on anything marked stale. Markets move.
- **Keep the workspace private.** It holds your ideas. Don't commit it to a public repo.

## FAQ

**Why didn't it give my idea a score?**
Scores invite arguing over the number. The question here is narrower: is there still room for this idea, for this buyer, in this region? That question has a checkable answer.

**Most of my ideas got CROWDED. Is it broken?**
Probably not. Most obvious ideas are already being built by someone. CROWDED isn't a no: it says buyers already pay for this and you need a reason to win. Run the next test, or add your edge if you have proof of one. If a rival is wrong (dead, different buyer, a waitlist), correct the row and run it again.

**Most of my ideas got KILL. Is it broken?**
Look at the flags. KILL now needs a platform that already ships it, a dominant incumbent, a blocking rule, or a done-for-you service. If the evidence for that flag is wrong, correct it and run again.

**Can a KILL be overturned?**
Yes, with evidence. Change the rows, then run `verdict` again. The dissent field in `check.json` already holds the strongest case against the kill, so start there.

**What's the difference between UNKNOWN and SURVIVES?**
SURVIVES means every required search ran and nothing killed the idea. UNKNOWN means something that decides the verdict can't be found online and isn't something you've told it yet. The report says exactly what, and asks you the parts only you can answer. Answer them and run it again.

**Does it use my data or send it anywhere?**
The skill sends nothing anywhere itself. Your agent's search tool sees the queries, the same as any search you'd run. Everything else stays in your workspace folder.

**Can I use it in another language?**
Yes. The agent can talk to you in your language. Region packs define which languages it searches in, and those come from the market, not from you.
