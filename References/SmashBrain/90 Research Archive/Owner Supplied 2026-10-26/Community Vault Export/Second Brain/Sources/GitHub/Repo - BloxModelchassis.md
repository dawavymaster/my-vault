> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/LanUAriesEchos/BloxModelchassis"
---
# Repo - BloxModelchassis

**Source:** https://github.com/LanUAriesEchos/BloxModelchassis

## What it is
A bus chassis built on top of A-Chassis (work in progress, 0 stars).

## Key concepts and lessons
- Three plugin types: normal A-Chassis plugins, BloxModelChassis server plugins (bus logic), client plugins.
- A 'CoreRun' script manages and logs everything; it can print values to the console for bug reports.
- It phones home to GitHub for update checks when HTTP requests are on; be aware of any model that makes HTTP calls.

## APIs and patterns
- HttpService (update check)

## Skills
- Skill - Vehicles and Chassis
- Skill - Bug Fixing and Debugging

## Related
- [[Repo - A-Chassis]]

## In my existing vault
- VehicleSeat

Back to Second Brain Home
