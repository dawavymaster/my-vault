> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/lisphm/A-Chassis"
---
# Repo - A-Chassis

**Source:** https://github.com/lisphm/A-Chassis

## What it is
The most-used free, open-source car chassis kit on Roblox (v1.7.2). Beginner-friendly with a plugin system; used by hundreds of games.

## Key concepts and lessons
- Install: download the .rbxm from Releases (or the Creator Store model) and drop it into a car model.
- Configuration is done in the **Tune** module (engine, gears, suspension, steering).
- Extend with plugins instead of editing the core, which keeps you upgradeable.
- Used as the base by [[Repo - BloxModelchassis]] and many emergency vehicle kits.

## APIs and patterns
- VehicleSeat throttle/steer
- constraints: HingeConstraint (wheels), SpringConstraint (suspension)

## Skills
- Skill - Vehicles and Chassis

## Related
- [[Repo - BloxModelchassis]]
- [[Repo - Emergency Vehicle Creator]]

## In my existing vault
- VehicleSeat
- VehicleSeat Controls
- HingeConstraint and PrismaticConstraint

Back to Second Brain Home
