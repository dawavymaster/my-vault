> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/evaera/Cmdr"
---
# Repo - Cmdr

**Source:** https://github.com/evaera/Cmdr

## What it is
A type-safe, extensible in-game command console for admin tools and debugging (534 stars). Docs: eryn.io/Cmdr.

## Key concepts and lessons
- Custom commands and argument types with autocomplete and validation as you type.
- Client and server both validate input; server stays authoritative.
- Great for dev/debug commands: give coins, teleport, spawn NPCs while testing.
- Lock commands behind permission checks (group rank or user IDs).

## APIs and patterns
- `Cmdr:RegisterDefaultCommands()`
- command definition modules + server implementation modules
- BeforeRun hooks for permissions

## Skills
- Skill - Bug Fixing and Debugging
- Skill - Tooling (Rojo, CI, Testing)
- Skill - Security and Anti-Exploit

## Related
- [[Repo - TopbarPlus]]

## In my existing vault
- Admin Abuse Events
- Text Chat Commands
- Testing and QA

Back to Second Brain Home
