# Install guide

kill-or-build is one folder, `skills/kill-or-build/`, containing a `SKILL.md`, a Python script and some reference files. Installing it means putting that folder where your agent looks for skills.

- [Before you start](#before-you-start)
- [Option 1: one command for every agent (recommended)](#option-1-one-command-for-every-agent-recommended)
- [Option 2: per-agent install](#option-2-per-agent-install)
- [Option 3: manual install from a git clone](#option-3-manual-install-from-a-git-clone)
- [Check that it works](#check-that-it-works)
- [Update and remove](#update-and-remove)
- [Troubleshooting](#troubleshooting)

## Before you start

You need:

| What | Why | Check |
|---|---|---|
| An agent with web search | The skill searches the market | Ask your agent to search for something |
| Python 3.8+ (3.9+ if you set a `timezone`) | Computes the verdicts | `python3 --version` (Windows: `py --version`) |
| Node.js 18+ (Option 1 only) | Runs the `skills` installer | `node --version` |

You don't need any API keys, pip packages or accounts.

> **Read skills before you install them.** A skill runs with your agent's permissions. This one only searches, fetches pages and writes files in your workspace folder, but you should check that yourself. Start with `skills/kill-or-build/SKILL.md`.

## Option 1: one command for every agent (recommended)

The open [`skills`](https://github.com/vercel-labs/skills) installer puts the skill in the shared `~/.agents/skills/` folder, which most agents read, and links it into the agents that don't.

```bash
# install for your user, every project
npx skills add ahmedelakkad/kill-or-build -g

# or pick agents
npx skills add ahmedelakkad/kill-or-build -g -a claude-code -a codex -a opencode -a gemini-cli -a cursor -a github-copilot -a hermes-agent
```

When run without `-g`, it installs into the current project only, under `./.agents/skills/` and the matching folders for each agent.

Result for a user install:

```text
~/.agents/skills/kill-or-build        read by Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot
~/.claude/skills/kill-or-build  ->    symlink for Claude Code
~/.hermes/skills/kill-or-build  ->    symlink for Hermes Agent (with -a hermes-agent)
```

If Hermes is the only agent you pick, the installer copies the folder instead of linking it. A copy doesn't change when you update, so run the same `add` command again to refresh it. Alternatively, have Hermes read the shared folder by adding it once to `~/.hermes/config.yaml`:

```yaml
skills:
  external_dirs:
    - ~/.agents/skills
```

## Option 2: per-agent install

Pick your agent. Each one has a **user** location, available in every project, and a **project** location, which you can commit so your team gets it too.

### Hermes Agent

```bash
hermes skills install ahmedelakkad/kill-or-build/skills/kill-or-build --category research
```

The identifier format is `owner/repo/path-to-skill`. Check it with `hermes skills list`, then use it as `/kill-or-build` or just ask in plain words.

Manual install: copy or symlink the folder to `~/.hermes/skills/research/kill-or-build/`. Hermes also loads project skills from `./.hermes/skills` and `./.agents/skills` after you run `hermes skills trust` in that repo.

### Claude Code

**As a plugin (recommended for Claude Code).** In a Claude Code session, run:

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

That one-step form needs Claude Code 2.1.275 or later. On older versions, add the marketplace first, then install:

```text
/plugin marketplace add ahmedelakkad/kill-or-build
/plugin install kill-or-build@kill-or-build
```

The same commands work in your shell as `claude plugin ...`. Plugin skills carry the plugin name as a prefix, so you run it as `/kill-or-build:kill-or-build`, or just ask in plain words and Claude loads it from the description. The plugin updates only when a new version is released; turn on auto-update for the marketplace under **Marketplaces** in `/plugin`, or run `/plugin update kill-or-build`.

**As a plain skill.** `npx skills` and the manual install put it in one of these folders:

| Scope | Folder |
|---|---|
| User | `~/.claude/skills/kill-or-build/` |
| Project | `.claude/skills/kill-or-build/` |

Run it with `/kill-or-build`, or ask in plain words and Claude loads it from the description. Personal skills don't load in Claude's cloud sessions. For those, commit the project folder. Pick one way to install, not both, or Claude Code lists the skill twice.

### Codex (CLI and IDE extension)

| Scope | Folder |
|---|---|
| User | `~/.agents/skills/kill-or-build/` |
| Project | `.agents/skills/kill-or-build/` (Codex looks in every folder from where you start it up to the repo root) |

Mention it with `$kill-or-build`, or list your skills with `/skills`. Codex follows symlinks. If the skill doesn't show up, restart Codex.

### OpenCode

| Scope | Folder |
|---|---|
| User | `~/.config/opencode/skills/kill-or-build/` (it also reads `~/.agents/skills` and `~/.claude/skills`) |
| Project | `.opencode/skills/kill-or-build/` (it also reads `.agents/skills` and `.claude/skills`) |

Check it with `opencode debug skill`.

### Gemini CLI

Install it as an extension:

```bash
gemini extensions install https://github.com/ahmedelakkad/kill-or-build
```

Check it with `gemini extensions list`; the skill shows under "Agent skills". Or install only the skill:

```bash
gemini skills install https://github.com/ahmedelakkad/kill-or-build.git --path skills/kill-or-build
```

| Scope | Folder |
|---|---|
| User | `~/.gemini/skills/kill-or-build/` or `~/.agents/skills/kill-or-build/` |
| Project | `.gemini/skills/kill-or-build/` or `.agents/skills/kill-or-build/` |

Check it with `gemini skills list`. Gemini asks for your consent the first time it activates the skill.

### Cursor

| Scope | Folder |
|---|---|
| User | `~/.cursor/skills/kill-or-build/` or `~/.agents/skills/kill-or-build/` |
| Project | `.cursor/skills/kill-or-build/` or `.agents/skills/kill-or-build/` |

`~/.agents/skills/` is the only folder that both Cursor's agent window and its terminal UI read.

### GitHub Copilot

| Scope | Folder |
|---|---|
| User | `~/.copilot/skills/kill-or-build/` or `~/.agents/skills/kill-or-build/` |
| Project | `.github/skills/kill-or-build/`, `.claude/skills/kill-or-build/` or `.agents/skills/kill-or-build/` |

Copilot's cloud agent only sees project skills, or skills in `.copilot/skills` in your dotfiles repo.

### Any other agent

If your agent can run shell commands and search the web but has no skill system, clone the repo and start each session with:

```text
Read skills/kill-or-build/SKILL.md and follow it for these ideas: ...
```

Chat apps that can't run Python can't compute verdicts, so they can't run this skill properly.

## Option 3: manual install from a git clone

Cloning once and symlinking means `git pull` updates every agent at the same time.

**macOS and Linux:**

```bash
git clone https://github.com/ahmedelakkad/kill-or-build.git ~/src/kill-or-build
mkdir -p ~/.agents/skills
ln -s ~/src/kill-or-build/skills/kill-or-build ~/.agents/skills/kill-or-build

# Claude Code reads its own folder
mkdir -p ~/.claude/skills
ln -s ~/src/kill-or-build/skills/kill-or-build ~/.claude/skills/kill-or-build
```

**Windows (PowerShell):** copy the folder instead, because symlinks need admin rights or Developer Mode.

```powershell
git clone https://github.com/ahmedelakkad/kill-or-build.git $HOME\src\kill-or-build
New-Item -ItemType Directory -Force $HOME\.agents\skills | Out-Null
Copy-Item -Recurse $HOME\src\kill-or-build\skills\kill-or-build $HOME\.agents\skills\
```

Copy only `skills/kill-or-build/`, not the whole repo. The agent needs the folder that contains `SKILL.md`.

## Check that it works

**1. The script runs.** Use the folder you installed to:

```bash
SKILL=~/.agents/skills/kill-or-build        # or ~/.claude/skills/kill-or-build, etc.
python3 $SKILL/scripts/kob.py init /tmp/kob-smoke
python3 $SKILL/scripts/kob.py new /tmp/kob-smoke --title "Test idea" --buyer "small cafés"
python3 $SKILL/scripts/kob.py verdict /tmp/kob-smoke/ideas/test-idea
rm -rf /tmp/kob-smoke
```

The last step should print `"verdict": "UNKNOWN"` with a list of `coverage_missing` items. That's correct for an idea that hasn't been researched yet. The script works.

**2. The agent sees it.** Open your agent and ask:

```text
Which skills do you have? Is kill-or-build one of them?
```

**3. A real run.** Try a small idea in a single region:

```text
kill-or-build: shift scheduling app for independent cafés, US only
```

The agent should ask up to 4 quick questions or show a one-line reading ("Checking: ... for ... in ..."), then search, write the idea folder and report a verdict.

## Update and remove

| Installed with | Update | Remove |
|---|---|---|
| `npx skills` | `npx skills update -g` | `npx skills remove -g kill-or-build` |
| Claude Code plugin | `/plugin update kill-or-build` | `/plugin uninstall kill-or-build@kill-or-build` |
| Hermes | `hermes skills update` | `hermes skills uninstall kill-or-build` |
| Gemini CLI extension | `gemini extensions update kill-or-build` | `gemini extensions uninstall kill-or-build` |
| Gemini CLI skill | reinstall with `gemini skills install ...` | `gemini skills uninstall kill-or-build` |
| git clone + symlink | `git -C ~/src/kill-or-build pull` | delete the symlinks, then the clone |
| Copied folder | copy the new version over it | delete the folder |

Updating never touches your workspace. Your ideas and evidence live in `./ideas-lab` or wherever you put them, not in the skill folder.

## Troubleshooting

| Problem | Fix |
|---|---|
| The agent doesn't list the skill | Check that the folder layout is `<skills dir>/kill-or-build/SKILL.md`, not `<skills dir>/kill-or-build/skills/kill-or-build/SKILL.md`. Then restart the agent |
| `python3: command not found` on Windows | Tell the agent to use `py` instead of `python3` |
| `timezone` errors | Upgrade to Python 3.9+, or leave `timezone` empty in `config.json` |
| Every verdict is UNKNOWN | Usually the search tool failed or returned little. Look at `searches.csv` for `failed` and `blocked` rows. A better search tool fixes this. The skill won't guess |
| The verdict says INCOMPLETE | The evidence files have errors, and `verdict.json` lists them. The agent should fix them and run the verdict again. If it reports INCOMPLETE as a result, ask it to finish |
| Two copies of the skill show up | You installed it in both a user and a project folder, or in two folders the agent reads. Remove one |
