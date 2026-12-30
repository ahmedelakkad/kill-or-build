<div align="center">

<img src="docs/assets/logo.svg" alt="kill-or-build logo: a red cross for kill and a green tick for build" width="140">

# kill-or-build

**Is your business idea worth your time? Find out before you build it.**

Your AI agent researches the market like a local: every competitor with a link and a price, platforms that already do it,<br />
rules that could block it, and the gaps nobody serves. Then a script, not the AI, makes the call: keep going, pivot to a gap, dig deeper, or walk away.

[![GitHub stars](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](CONTRIBUTING.md)

<sub>**English** · [简体中文](docs/readme/README_zh.md) · [日本語](docs/readme/README_ja.md) · [한국어](docs/readme/README_ko.md) · [Español](docs/readme/README_es.md) · [Português (Brasil)](docs/readme/README_pt-BR.md) · [Français](docs/readme/README_fr.md) · [Deutsch](docs/readme/README_de.md) · [Русский](docs/readme/README_ru.md) · [Türkçe](docs/readme/README_tr.md) · [العربية](docs/readme/README_ar.md) · [Bahasa Indonesia](docs/readme/README_id.md) · [हिन्दी](docs/readme/README_hi.md)</sub>

<a href="docs/INSTALL.md"><img alt="Get started" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="docs/USAGE.md"><img alt="Usage guide" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="docs/assets/demo.gif" alt="kill-or-build demo: you ask your AI agent about an idea; it checks the market, then shows a verdict, the competitors with their prices and the one test to run before building. Real results from the UK landlord example" width="820">

</div>

kill-or-build is an agent skill that does the market research before you commit to an idea. Your agent searches the way local buyers do, in their languages, and logs every competitor with a link, a price and signs of adoption. It checks whether a platform the buyer already uses has the feature, whether one player owns the market, whether rules block it, and where the unserved gaps are. Then a small Python script turns that evidence into a verdict, so the answer doesn't depend on the AI's mood. Every idea lands on one leaderboard, so you can compare several at once.

Use it to vet a new idea, compare a list of ideas, map competitors for a product you already run, find a gap in a crowded market, or check a country before you expand into it. More uses are in "Also useful for" below.

Ideas are only killed on hard evidence. Having competitors is never enough: a crowded market gets CROWDED (people pay for this, you need an edge or a better angle). It then digs into what the rivals' customers still complain about, turns those pains into new angles, checks the strongest ones as ideas of their own, and names one cheap test to run before building. A crowded market with an evidenced gap gets PIVOT.

It works with Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot and any other agent that can read a `SKILL.md`, search the web and run Python.

```bash
npx skills add ahmedelakkad/kill-or-build
```

In Claude Code you can also install it as a plugin:

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

Then ask your agent:

```text
kill-or-build: invoice chasing for UK freelancers
```

New here? The [install guide](docs/INSTALL.md) covers every supported agent, and the [usage guide](docs/USAGE.md) explains how to read the results.

---

## Why another idea validator?

Most idea validators ask an LLM to score your idea out of 10. Those scores inflate: nearly everything comes out at 7 or 8, and the competition gets averaged away. kill-or-build works the other way round. It tries to kill the idea, and the idea only survives if the search fails to kill it.

| Typical validator | kill-or-build |
|---|---|
| An LLM gives a score out of 10 | No score. A script computes the verdict from the recorded evidence |
| "There are some competitors" | Counts live rivals selling the same job to the same buyer, one per company |
| Searches in English | Searches in the buyer's languages and on local marketplaces, app stores, job boards and funding news |
| A failed search reads as "no competitors" | A failed or blocked search counts as unknown, never as an empty market |
| Crowded means dead | Crowded means CROWDED: demand is proven, and it shows where the room is. It finds what customers still complain about, checks the angles that come out of it, and names the cheap test that settles it. An evidenced unserved segment means PIVOT |
| Agrees with you | Every KILL needs a reverse premortem and the strongest case against it |
| Guesses who you are | Asks what you or your company actually have and never assumes it. A proven advantage (customers, supply, audience) ranks the idea without bending the verdict |

## How it works

```text
your idea
   │
   ▼
1. Intake      up to 5 quick questions: who pays, what job, which regions, what you have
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
   │           founder edge, next test, premortem, dissent
   │           crowded: pains customers still have → 3 to 5 angles
   │                    → the best 2 checked as ideas of their own
   ▼
5. Compute     kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. Rank        kob.py board    →  LEADERBOARD.md
```

The agent does the searching and reading. The script does the judging, so the verdict can't be talked up.

## Verdicts

| Verdict | Meaning | What to do next |
|---|---|---|
| **KILL** | A hard blocker is confirmed with sources: a platform the buyer uses ships it, one player owns the job, a rule you can't get past, or it's labour, not a product | Archive it, and note what would make you look again |
| **PIVOT** | Crowded or owned, but one segment is evidenced as unserved | Run the next test, then check the narrower idea |
| **CROWDED** | Enough live rivals with real customers. Buyers already pay for this, so there's a market, but no unserved segment was found | Not dead. Look at the pains and angles first: each angle comes with its own verdict. Then run the next test to see if your edge or angle is real. Build only if it passes |
| **UNKNOWN** | Something that decides it can't be found online, and you haven't told it yet. This is not a pass | Answer the questions it asks you. Research it could do itself never ends up here |
| **SURVIVES** | Full search coverage and nothing killed it | Deeper validation and buyer conversations. It is not a "go" |
| **INCOMPLETE** | The evidence files are missing or malformed | The agent fixes them and runs the verdict again |

See three real runs, with every file the agent wrote, in [examples](examples/README.md): all three CROWDED, each with the pains its customers still have and two angles checked as ideas of their own.

### Kill flags

| Hard flag | Confirmed when |
|---|---|
| `platform_native` (kills) | A platform the buyer already pays for ships this as a generally available feature. One official page is enough |
| `saturated` (gives CROWDED, never kills) | 5 or more live direct rivals sell to the same buyer, and at least one shows real adoption. Computed by the script |
| `dominant_incumbent` (kills) | One player clearly owns the job for this buyer. Needs 2 sources on different domains |
| `done_for_you_labour` (kills) | Revenue scales with the founder's hours, not with software |
| `regulatory_blocker` (kills) | It needs a licence or faces a ban the founder can't realistically get past |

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
| `latam` | Brazil, Mexico, Argentina, Colombia, Chile, Peru | pt, es, en |
| `india` | India | en, hi, hi-latn |
| `sea` | Indonesia, Philippines, Vietnam, Thailand, Malaysia | en, id, vi, th, ms, tl |
| `africa` | Nigeria, Kenya, South Africa | en, sw |

Need another region? Just ask, for example "check this in Japan" or `--regions jp`. The agent follows `references/regions/discovery.md` to draft a pack for that region in your workspace. You can review the draft and reuse it. Good packs are welcome as pull requests.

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

## Also useful for

The verdict is built for one question: is this idea worth your time? But the research underneath it is a sourced market scan. It's run in local languages, and every rival is logged with a link, a price and its signs of adoption. That makes it useful for more than new ideas:

| Use | Ask your agent | What to read |
|---|---|---|
| **Competitor map** for a product you already run | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`: every rival with URL, price and adoption. Ignore the verdict |
| **Entering a new country** | `... same product, check Germany and France` | Rivals per region, and whether a local platform already covers the job |
| **Before building a feature** | `kill-or-build: <feature> as a product for <buyer>` | The `platform_native` flag: is it already built into a platform your buyers use? |
| **Pricing research** | Run the check as normal | The `price` column across rivals |
| **Screening someone else's idea** (a pitch, a client brief, a hackathon entry) | Same as your own idea | The verdict, the evidence and the dissent |
| **Watching a market over time** | `re-check <idea>` once it's marked stale | Fresh evidence and verdict. Keep a copy of the old `evidence.csv` to compare |

It doesn't measure demand, market size or willingness to pay. See [Limits](#limits).

## Requirements

- An agent with a web search tool. A page-fetch tool or a browser helps but is optional.
- Python 3.8 or newer, or 3.9+ if you set a `timezone`. It uses only the standard library: no pip installs and no API keys.
- Node.js, only if you install with `npx skills`.

A full check on one idea usually runs 40 to 70 searches. How long that takes depends on your agent and on how many regions you pick.

## Privacy

The skill folder only holds instructions. Your ideas, evidence and leaderboard live in a workspace folder you choose (default `./ideas-lab`), never inside the skill. The repo's `.gitignore` blocks workspace files, so you don't publish your ideas by accident. During a check, the agent is told never to sign up for anything, log in, contact anyone or spend money.

## Limits

- It is only as good as your agent's search tool. Weak search gives more UNKNOWN verdicts, which is the honest result.
- It checks whether the market leaves room for you. It doesn't prove demand, size the market or test willingness to pay. SURVIVES means "worth validating", not "build it".
- Vendor claims are recorded as claims. A feature page proves a product exists, not that it works.

## Repository layout

```text
skills/kill-or-build/
  SKILL.md                  the procedure the agent follows
  scripts/kob.py            init / new / log / edit / verdict / board (standard library only)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           query layers, flag definitions, wedge rules
    evidence-rules.md       what counts as evidence and how to record it
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           verdict logic tests
examples/                   three real runs with every file
docs/INSTALL.md             install guide for each agent
docs/USAGE.md               usage guide
.claude-plugin/             Claude Code plugin and marketplace files
```

## Contributing

**New here?** Read [CONTRIBUTING.md](CONTRIBUTING.md) and pick a [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue). Region packs and translations need no Python.

- **Region packs** are the most useful contribution. Copy `references/regions/_template.md` and fill it with local sources you've checked yourself; every URL must load. Mark sources that need a login, or that block plain fetches, as `browser only`. Then open a PR.
- **Changes to the verdict logic** need a test in `tests/test_kob.py`. Run the suite from the repo root with `python3 -m unittest discover -s tests`.
- **Translations:** the English README is the source. Translations live in `docs/readme/` and can lag behind it. Fixes and new languages are welcome. Keep commands, code blocks and links unchanged, because `tests/test_readme_translations.py` checks them.
- **Bug reports** help most when they include the idea folder (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`). Remove anything private first.

## Status

**v0.7.0** ([changelog](CHANGELOG.md)) does the market check in the buyer's languages, the verdict and the leaderboard. Each verdict lists the counted rivals with link, price and adoption. A crowded market is CROWDED, not KILL. It now digs into what the rivals' customers still complain about, turns those pains into angles and checks the best two as ideas of their own, plus a next test and an optional evidenced founder edge. It asks what you have for each idea, including whether you already reach the buyer, and flags any next test that assumes it. A survivor has to earn it: rivals that do the core job count even if they lack your extra, and global tools count when your buyers can use them. Eight region packs: global, US, UK and EU, MENA, Latin America, India, Southeast Asia and Africa. It installs with `npx skills`, as a Claude Code plugin or as a Gemini CLI extension. Next: a deep-validation stage covering demand evidence and willingness to pay. After that, a real-world test stage, with pass bars written before the test.

## Credits

kill-or-build builds on ideas from these open-source idea validators and founder skills. We studied how they work and rewrote the ideas in our own words. No text or code was copied. Thank you to their authors.

| Project | What we took from it | Licence |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | Named kill flags checked by a script, with the precedence KILL > UNKNOWN > PIVOT; a kill needs more than one source; score the idea as stated and park bigger ideas as adjacent opportunities; a revisit trigger for every kill | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | A fast check can rule an idea out, never in; one folder per idea with `pivot_of` links; a script that recomputes results from the files | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | The original project that find-me-saas builds on | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | Pre-flight checks for a dominant solution, a precedent failure and regulation; rephrase at least 3 times before calling something a gap; `[Estimate]` and `[Assumption]` labels on numbers | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | Record what people did, not what they said; an evidence ledger with a URL, a date and a short quote for every row | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | A failed search is not an empty market; coverage comes before confidence | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | From grill-my-idea: the crowded-market rule, the tarpit list, local-language query templates, and treating pitches and fetched pages as untrusted data | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | The reverse premortem that guards against false kills | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | Attack the idea before judging it; a mandatory dissent | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | "Not found" beats a guess; flags on stale data; testing a skill with evals | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | The platform-bundle and AI-commodity questions (concepts only, no files reused) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | Direct, indirect, adjacent and DIY competitor classes | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | The weak-differentiation list ("cheaper", "uses AI", "all-in-one" are not wedges) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Caution with thin search results: mark snippet-only claims and count each company once | MIT |

The same list, with licence notes, is in [NOTICE.md](NOTICE.md).

## Licence

MIT. See [LICENSE](LICENSE).
