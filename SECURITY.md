# Security policy

kill-or-build is a set of instructions plus one standard-library Python script. It runs locally, makes no network calls of its own and stores nothing outside your workspace folder. The web searches are done by your agent's own tools.

## Reporting a problem

Please don't open a public issue for a security problem. Use the **Report a vulnerability** button on this repository's [Security tab](https://github.com/ahmedelakkad/kill-or-build/security) instead. Only the maintainers can see those reports.

Useful things to include:

- what an attacker could do, and what they need first (for example a crafted region pack or evidence file);
- steps to reproduce;
- the version (`version` in `skills/kill-or-build/SKILL.md`).

You should get a reply within a week. Only the latest release is supported.

## In scope

- `scripts/kob.py` reading or writing files outside the workspace, or executing content from workspace files.
- Instructions in the skill that could make an agent leak private data, sign up for services or contact people.
