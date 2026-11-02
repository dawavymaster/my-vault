> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/Roblox/creator-docs"
---
# Repo - Roblox creator-docs

**Source:** https://github.com/Roblox/creator-docs

## What it is
Roblox's official open-source documentation (the source of create.roblox.com/docs): guides, tutorials and a read-only Engine API reference. 862 stars. The wishlist also listed `Roblox/creator-doc` (no s), which is a dead link (404); this is the real repo.

## Key concepts and lessons
- Docs live under `content/en-us/<area>/` as Markdown, so you can read any page straight from GitHub.
- Key areas: animation (curve editor, IK, events), effects (beams, trails, particle emitters, highlights, lights), ui (layouts, 9-slice, rich text, drag detectors, proximity prompts), characters (pathfinding, emotes, adaptive animation), physics (assemblies, mover and mechanical constraints, network ownership), performance-optimization (identify, improve, monitor, scene analysis), cloud-services (data stores vs memory stores, cross-server messaging, HTTP, secrets), production/monetization (passes, developer products, subscriptions, price optimization, engagement payouts), environment (lighting, atmosphere, post-processing), parts (meshes, terrain, procedural models, solid modeling), art/modeling (Blender plugin, rigging, skinning, export requirements), luau, scripting (attributes, multithreading, scheduler).
- Contribution rule worth copying for your own notes: prefer general pages ('Building User Interfaces') over one-off recipes.

## APIs and patterns
- `content/en-us/art/modeling/roblox-blender-plugin.md`: official Blender to Studio pipeline
- `content/en-us/art/modeling/export-requirements.md`: polycount, scale and rig rules for imports
- `content/en-us/physics/network-ownership.md`: who simulates a part
- `content/en-us/cloud-services/data-stores-vs-memory-stores.md`

## Skills
- Skill - Scripting (Luau)
- Skill - Blender and Model Making
- Skill - Animation
- Skill - VFX and Particles
- Skill - UI and GUI
- Skill - Performance
- Skill - Monetization
- Skill - Map Building
- Skill - Studio Basics

## Related
- [[Repo - Luau]]
- [[Repo - Rojo]]

## In my existing vault
- Roblox Wiki
- Roblox Dev Index
- Current Engine
- Building and Physics
- UI and Interface
- Engine Services

Back to Second Brain Home
