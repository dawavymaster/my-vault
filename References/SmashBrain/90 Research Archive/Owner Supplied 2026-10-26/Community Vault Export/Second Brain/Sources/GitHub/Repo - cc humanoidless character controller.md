> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/00826/cc"
---
# Repo - cc humanoidless character controller

**Source:** https://github.com/00826/cc

## What it is
A character controller + replicator that doesn't use a Humanoid at all. Has its own camera, input and viewport modules.

## Key concepts and lessons
- Gotcha 1: it replaces PlayerModule, so you put an **empty** PlayerModule + PlayerScriptsLoader in StarterPlayerScripts to disable the default one.
- Gotcha 2: positions are replicated as 24-bit integers (i24) in a buffer; past the range they overflow. Raise `replication.precision` to trade accuracy for range.
- Why go humanoidless: full control over movement and far less network/CPU cost for many characters.

## APIs and patterns
- `buffer` packing for replication
- UnreliableRemoteEvent
- custom PlayerModule override

## Skills
- Skill - Player Movement and Character Controllers
- Skill - Networking and Client-Server
- Skill - Cameras
- Skill - Performance

## Related
- [[Repo - griffin-lora rbx-character-controller]]
- [[Gist - ImXirvin Movement Controller]]

## In my existing vault
- Character Controller Library
- Luau buffer Library
- Humanoid Basics

Back to Second Brain Home
