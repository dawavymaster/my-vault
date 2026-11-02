---
title: "GitHub Actions lint and format workflow"
tags: [tools, ci, github-actions, lint, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# GitHub Actions lint and format workflow

## Purpose
If SMASH tooling code (installers, builders, pure modules, snapshots) moves into a GitHub repository, every push gets a free, secret-free check: selene lint, StyLua format check, the Python builders' self-tests and the limits audit. No Roblox credentials are involved. This is the safe first CI step.

## Mechanism
- **GitHub Actions** runs YAML workflows on events (push, pull_request). Jobs run on hosted runners such as `ubuntu-latest`.
- **`CompeyDev/setup-rokit@v0.2.1`** installs Rokit and the tools in `rokit.toml`. Its inputs:
  - `version`;
  - `path` (the folder with `rokit.toml`, `aftman.toml` or `foreman.toml`);
  - `cache` (off by default, because the README says caching can be slower);
  - `token` (defaults to the job token, to avoid GitHub rate limits).
- **`JohnnyMorganz/stylua-action@v5`** is an alternative that installs StyLua alone. Its README warns that `version: latest` can break CI when formatting changes, so pin it.
- **The Roblox demo** used `Roblox/setup-foreman@v1` plus cache steps and separate lint and format jobs.

## Workflow (proposal; validated as YAML, not run on GitHub)
```yaml
# .github/workflows/checks.yml
name: SMASH tooling checks
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  luau-quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: CompeyDev/setup-rokit@v0.2.1
      - name: Lint (selene)
        run: selene tools/ src/
      - name: Format check (StyLua)
        run: stylua --check tools/ src/

  python-checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Pillow for image tools
        run: python -m pip install pillow==12.3.0 numpy
      - name: Self-checks
        run: |
          python -I tools/imgtools.py ci_out
          python -I tools/limits_audit.py
          python -I tools/oc.py
      - name: Limits audit on snapshot
        run: python -I tools/limits_audit.py snap/
```

## Applying it to SMASH
- **There is no GitHub repo for SMASH today**, and the vault isn't one. Creating one, pushing code and enabling Actions are owner decisions. GitHub integration was one of the downloads the owner excluded on 2026-10-14. This note is a ready-to-use proposal.
- **Keep secrets out of this workflow entirely.** Live-game tests are a separate, opt-in job ([41](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md)).
- **Exclude snapshot folders** from StyLua (`.styluaignore`), and run selene there against a baseline only ([25](25%20selene%20lint%20recipe.md)).
- **`permissions: contents: read`** follows least privilege. The job can't push or comment.

## Failure checklist
- `version: latest` for formatters.
- Running StyLua `--check` over legacy snapshot code, which always fails.
- Granting write permissions by default.
- Pip installs without pinned versions.
- Forgetting that selene exits 1 on warnings (tested). Decide whether warnings fail CI.

## Sources
- [setup-rokit README](https://github.com/CompeyDev/setup-rokit): raw read 2026-10-25; latest tag v0.2.1.
- [stylua-action README](https://github.com/JohnnyMorganz/stylua-action): raw read 2026-10-25.
- [Roblox/place-ci-cd-demo cicd.yml](https://github.com/Roblox/place-ci-cd-demo/blob/production/.github/workflows/cicd.yml): read in full.
- Local selene and StyLua exit-code tests.

## Evidence limits
The YAML was checked for syntax with PyYAML (see the next exercise) but never run on GitHub. The action versions are those seen today.

## Next exercise
If the owner creates a private repo for tooling, add this workflow with a deliberately mis-formatted file and confirm the format job fails. Then fix it and confirm it passes.

Related: [Track P index](INDEX.md) · [41 Luau Execution job](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md) · [22 Rokit](22%20Rokit%20toolchain%20pinning%20recipe.md) · [C08 GitHub MCP](../Tools%20Plugins%20Integrations/08%20GitHub%20official%20MCP%20server%20in%20read-only%20mode.md)
