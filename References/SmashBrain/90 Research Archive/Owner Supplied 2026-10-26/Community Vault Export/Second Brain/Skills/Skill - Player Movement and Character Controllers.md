> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Player Movement and Character Controllers

Custom movement: sprint, dash, wall-run, humanoid-less controllers.

## Key ideas
- Gist movement controller shows a clean client-side state machine.
- 00826/cc and griffin-lora controllers replace the Humanoid for full control (harder, more performant).
- Keep movement on the client, validate speed on the server.
- Quick tweaks: `Humanoid.WalkSpeed` / `JumpPower` (or `JumpHeight`) on the server; sprint by changing WalkSpeed from a validated remote.
- Following objects: AlignPosition/AlignOrientation (see Guide - Pet Follow System).

## How-to guides and references
- Guide - Pet Follow System
- Guide - Custom Sprint and Stamina
- Guide - Mobile and Console Input

## Sources
- Gist - ImXirvin Movement Controller
- Repo - cc humanoidless character controller
- Repo - griffin-lora rbx-character-controller

## Related skills
- [[Skill - Cameras]]
- [[Skill - Animation]]
- [[Skill - Networking and Client-Server]]
- [[Skill - Security and Anti-Exploit]]

## In my existing vault
- Movement
- Humanoid Basics
- Humanoid Jump
- Character Controller Library

Back to Second Brain Home
