# Contributing to kill-or-build

Thanks for being here. kill-or-build gets better every time someone adds a region, a language, a test case or an honest "this verdict looks wrong". Most useful contributions need **no Python at all**.

If you're unsure where to start, look at issues labelled [`good first issue`](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue) or [`help wanted`](https://github.com/ahmedelakkad/kill-or-build/labels/help%20wanted). If you have an idea that isn't listed, open an issue first so we can agree on the shape before you spend time on it.

## Ways to help

| You know... | You can... | Effort |
|---|---|---|
| A market well (a country, a language, a trade) | Write or improve a **region pack** | 1-2 hours |
| Another language | Fix or add a **README translation** | 1 hour |
| How you used it | Report a **verdict that looks wrong**, with the idea folder | 10 minutes |
| Python | Fix bugs or improve the **verdict script** | varies |
| Nothing yet | Run it on one of your own ideas and tell us where the instructions confused your agent | 20 minutes |

## Region packs (most wanted)

A region pack tells the agent which languages buyers search in and where to find local evidence: tenders, job boards, marketplaces, funding news, reviews and registries. A good pack is what makes a verdict for that market trustworthy.

1. Copy `skills/kill-or-build/references/regions/_template.md` to `skills/kill-or-build/references/regions/<code>.md`. Use a short lowercase code, for example `japan`, `turkey` or `pk`. Check the shipped packs first: improving `latam`, `india`, `sea` or `africa` for your country is just as useful.
2. Fill in every section with sources **you have opened yourself**. Every URL must load real content, not a login page, a redirect to another country's site or an empty JavaScript shell. Write what you found in `## Access notes`.
3. Mark sources that need a login, or that block plain fetches, as `browser only`.
4. Keep `status: draft` unless you have used the pack on at least one real idea.
5. Add the pack to the regions table and the `regions/` line of the file tree in `README.md` and every translation in `docs/readme/` (copy the English row if you can't translate it), and to the table in `docs/USAGE.md`. `tests/test_release.py` checks this.
6. Open a pull request. Say which country you know it from and which sources you checked.

`references/regions/discovery.md` is the procedure an agent follows to draft a pack for a new region. It's a good checklist for humans too.

## Translations

The English `README.md` is the source of truth. Translations live in `docs/readme/README_<code>.md`.

- Keep commands, code blocks, links, headings and table rows in the same places, because `tests/test_readme_translations.py` checks them.
- Keep verdict words (`KILL`, `PIVOT`, `CROWDED`, `UNKNOWN`, `SURVIVES`) and product names in English.
- To add a language, add the file, add it to the language bar at the top of every README, and run the tests.
- Plain, natural sentences beat a word-for-word translation.

## Reporting a verdict that looks wrong

This is one of the most valuable things you can send. Open an issue with the **Verdict looks wrong** template and attach the idea folder: `idea.md`, `searches.csv`, `evidence.csv`, `check.json` and `verdict.json`. **Remove anything private first.** Say what you think the verdict should be and which evidence the agent missed or misread.

## Code changes

`kob.py` uses only the Python standard library and must keep running on Python 3.8. Please keep it that way: no third-party packages.

```bash
git clone https://github.com/ahmedelakkad/kill-or-build.git
cd kill-or-build
python3 -m unittest discover -s tests
```

- Any change to the verdict logic needs a test in `tests/test_kob.py`. A test that fails before your change and passes after it is ideal.
- The verdict stays deterministic: the script decides, never the model. Changes that let an AI "judge" the verdict won't be merged.
- Keep the evidence rules strict. Every claim needs a real URL, and failed searches never count as "no competitors".
- CI runs the tests on Linux, macOS and Windows.

## Writing style for docs

- Short, plain sentences. Write for someone whose first language may not be English.
- No em dashes; use a comma, a colon or a new sentence.
- Examples must be neutral and made up. Don't use a real person's or company's private idea.

## Pull request checklist

- [ ] `python3 -m unittest discover -s tests` passes.
- [ ] Docs updated if behaviour changed (`SKILL.md`, `docs/USAGE.md`, README).
- [ ] No personal data, API keys or private idea folders in the diff.

## Releasing (maintainers)

Every version bump ships the same things. `tests/test_release.py` fails if the version, the changelog, the Status lines or the region-pack lists disagree. The rest is on the maintainer, and none of it is optional.

1. Bump `version` in `skills/kill-or-build/SKILL.md`.
2. Add a `## x.y.z` entry at the top of `CHANGELOG.md`.
3. Rewrite the Status line in `README.md` and every translation in `docs/readme/` so it says what this version does and what comes next. Change the words, not just the number.
4. Update every description the release makes stale, in English and all translations: the README header and intro, the regions tables and file tree, `docs/USAGE.md`, the `SKILL.md` description and triggers, `examples/README.md`, and the GitHub About text and topics.
5. Push to `main` and wait for the tests to pass.
6. Tag `vx.y.z` and publish a GitHub release with short notes.

## Ground rules

Be kind and assume good faith. This project follows the [Code of Conduct](CODE_OF_CONDUCT.md). Security problems go through [SECURITY.md](SECURITY.md), not public issues.

By contributing you agree that your contribution is licensed under the [MIT License](LICENSE).
