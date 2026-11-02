> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Roblox/place-ci-cd-demo"
---
# Repo - place-ci-cd-demo

**Source:** https://github.com/Roblox/place-ci-cd-demo

## What it is
Roblox's sample CI/CD pipeline for a fully managed Rojo project (marked as not battle-tested). **Archived on GitHub**, so treat it as a reference design, not a maintained tool.

## Key concepts and lessons
- Pipeline: lint with **Selene**, check formatting with **StyLua**, build an .rbxl with **Rojo**, upload to a separate **test place**, run tests with the **Open Cloud Luau Execution** API, then deploy.
- Setup: a test place separate from production; an Open Cloud API key with `universe.places:write` and `universe.place.luau-execution-session:write`; store the key as a GitHub Actions secret, never in code.

## APIs and patterns
- Open Cloud Luau Execution API
- GitHub Actions secrets

## Skills
- Skill - Tooling (Rojo, CI, Testing)
- Skill - Security and Anti-Exploit

## Related
- [[Repo - Rojo]]
- [[Repo - jest-roblox]]

## In my existing vault
- CI for Roblox Projects
- Open Cloud Luau Execution
- Open Cloud API Keys
- Open Cloud Place Publishing

Back to Second Brain Home
