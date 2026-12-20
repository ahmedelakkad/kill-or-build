# kill-or-build

**Kill saturated business ideas fast. Rank the survivors.**

kill-or-build is an agent skill that checks whether a business idea is already taken, using evidence only. Give your AI agent one idea or twenty. It searches the market the way a local would and records every rival with a link. Then a small Python script computes the verdict. Most ideas die here, and that's the point. The few that survive go to the top of a leaderboard and earn your time.

It works with Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot and any other agent that can read a `SKILL.md`, search the web and run Python.

```bash
npx skills add ahmedelakkad/kill-or-build
```

Then ask your agent:

```text
kill-or-build: invoice chasing for UK freelancers
```

- [Install guide](docs/INSTALL.md): every supported agent, manual installs, updating and removing.
- [Usage guide](docs/USAGE.md): first run, reading verdicts, region packs, the CLI and the file formats.

---

## Why another idea validator?

Most idea validators ask an LLM to score your idea out of 10. Those scores inflate: nearly everything comes out at 7 or 8, and the competition gets averaged away. kill-or-build works the other way round. It tries to kill the idea, and the idea only survives if the search fails to kill it.

| Typical validator | kill-or-build |
|---|---|
| An LLM gives a score out of 10 | No score. A script computes the verdict from the recorded evidence |
| "There are some competitors" | Counts live rivals selling the same job to the same buyer, one per company |
| Searches in English | Searches in the buyer's languages and on local marketplaces, app stores, job boards and funding news |
| A failed search reads as "no competitors" | A failed or blocked search counts as unknown, never as an empty market |
| Crowded means dead | Crowded, with an evidenced unserved segment, means PIVOT, not KILL |
| Agrees with you | Every KILL needs a reverse premortem and the strongest case against it |

## How it works

```text
your idea
   │
   ▼
1. Intake      up to 4 quick questions: who pays, what job, which regions
   │
   ▼
2. Search      global baseline + region packs, in each region's languages
   │           layers: competitors, alternatives, workarounds, platforms,
   │                   marketplaces, funding, failures, regulation
   ▼
3. Record      evidence.csv  (every rival, price, adoption signal, with URL)
   │           searches.csv  (every query and fetch, failures included)
   ▼
4. Judge       check.json: kill flags citing evidence ids, wedge,
   │           premortem, dissent
   ▼
5. Compute     kob.py verdict  →  KILL / PIVOT / UNKNOWN / SURVIVES
   │
   ▼
6. Rank        kob.py board    →  LEADERBOARD.md
```

The agent does the searching and reading. The script does the judging, so the verdict can't be talked up.

## Verdicts

| Verdict | Meaning | What to do next |
|---|---|---|
| **KILL** | A hard kill flag is confirmed with sources | Archive it, and note what would make you look again |
| **PIVOT** | Crowded, but one segment is evidenced as unserved | Run the check again on the narrower idea |
| **UNKNOWN** | Not enough evidence either way. This is not a pass | Do the missing research it lists |
| **SURVIVES** | Full search coverage and nothing killed it | Deeper validation and buyer conversations. It is not a "go" |
| **INCOMPLETE** | The evidence files are missing or malformed | The agent fixes them and runs the verdict again |

### Kill flags

| Hard flag (kills) | Confirmed when |
|---|---|
| `platform_native` | A platform the buyer already pays for ships this as a generally available feature. One official page is enough |
| `saturated` | 5 or more live direct rivals sell to the same buyer, and at least one shows real adoption. Computed by the script |
| `dominant_incumbent` | One player clearly owns the job for this buyer. Needs 2 sources on different domains |
| `done_for_you_labour` | Revenue scales with the founder's hours, not with software |
| `regulatory_blocker` | It needs a licence or faces a ban the founder can't realistically get past |

Soft flags show on the leaderboard as warnings but never kill: `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity` and `unreachable_buyer`.

You can change the thresholds for each workspace. See [Configuration](docs/USAGE.md#configuration).

## Regions

A global baseline always runs. Region packs add local languages, search phrasing, platforms, marketplaces, tender portals, job boards and funding sources.

| Pack | Covers | Languages |
|---|---|---|
| `global` | Always on | en |
| `us` | United States | en |
| `uk-eu` | UK, Germany, France, Spain, Italy, Netherlands, Ireland, Sweden, Poland | en, de, fr, es |
| `mena` | GCC, Egypt, Jordan | en, ar |

Need another region? Just ask, for example "check this in Brazil" or `--regions br`. The agent follows `references/regions/discovery.md` to draft a pack for that region in your workspace. You can review the draft and reuse it. Good packs are welcome as pull requests.

## What you get

Each idea gets its own folder in your workspace:

```text
ideas-lab/
├── config.json              your regions, timezone, thresholds, founder profile
├── LEADERBOARD.md           every idea, ranked
├── regions/                 region packs the agent drafted for you
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              the idea, assumptions, status
    ├── searches.csv         every query and fetch, with status
    ├── evidence.csv         every rival, price and signal, with URL and date
    ├── check.json           flags, wedge, premortem, dissent
    └── verdict.json         the computed verdict
```

You also get a short report in chat. It gives the verdict and the three strongest pieces of evidence, which are named rivals with links and prices. It names the wedge, or says why there isn't one. And it says what would change the verdict.

## Requirements

- An agent with a web search tool. A page-fetch tool or a browser helps but is optional.
- Python 3.8 or newer, or 3.9+ if you set a `timezone`. It uses only the standard library: no pip installs and no API keys.
- Node.js, only if you install with `npx skills`.

A full check on one idea usually runs 40 to 70 searches. How long that takes depends on your agent and on how many regions you pick.

## Privacy

The skill folder only holds instructions. Your ideas, evidence and leaderboard live in a workspace folder you choose (default `./ideas-lab`), never inside the skill. The repo's `.gitignore` blocks workspace files, so you don't publish your ideas by accident. During a check, the agent is told never to sign up for anything, log in, contact anyone or spend money.

## Limits

- It is only as good as your agent's search tool. Weak search gives more UNKNOWN verdicts, which is the honest result.
- It checks whether the market is already taken. It doesn't prove demand, size the market or test willingness to pay. SURVIVES means "worth validating", not "build it".
- Vendor claims are recorded as claims. A feature page proves a product exists, not that it works.

## Repository layout

```text
skills/kill-or-build/
  SKILL.md                  the procedure the agent follows
  scripts/kob.py            init / new / verdict / board (standard library only)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           query layers, flag definitions, wedge rules
    evidence-rules.md       what counts as evidence and how to record it
    regions/                global, us, uk-eu, mena, _template, discovery
tests/test_kob.py           verdict logic tests
docs/INSTALL.md             install guide for each agent
docs/USAGE.md               usage guide
```

## Contributing

- **Region packs** are the most useful contribution. Copy `references/regions/_template.md` and fill it with local sources you've checked yourself; every URL must load. Mark sources that need a login, or that block plain fetches, as `browser only`. Then open a PR.
- **Changes to the verdict logic** need a test in `tests/test_kob.py`. Run the suite from the repo root with `python3 -m unittest discover -s tests`.
- **Bug reports** help most when they include the idea folder (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`). Remove anything private first.

## Status

v0.2 does the kill check and the leaderboard. Next: a deep-validation stage covering demand evidence and willingness to pay. After that, a real-world test stage, with pass bars written before the test.

## Credits and licence

MIT. Some ideas came from other open-source validators, and they're credited in [NOTICE.md](NOTICE.md). No text or code was copied.
