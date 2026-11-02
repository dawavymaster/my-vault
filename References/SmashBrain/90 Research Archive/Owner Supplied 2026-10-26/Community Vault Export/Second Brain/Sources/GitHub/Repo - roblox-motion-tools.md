> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/kaziislam11/roblox-motion-tools"
---
# Repo - roblox-motion-tools

**Source:** https://github.com/kaziislam11/roblox-motion-tools

## What it is
An AI-first animation workbench: a local MCP server + a Studio plugin with an animation viewport + an optional browser panel. Lets an AI agent inspect rigs and author, preview and validate animations. Blender is optional for mesh/rig/FBX tasks. 0 stars, very new.

## Key concepts and lessons
- Rig inspection for Motor6D, AnimationConstraint and Bone rigs (R6/R15).
- Starter clips (idle/walk/cast/slash), gait compiler that makes **in-place** walk/run cycles (Humanoid supplies forward travel), loop-seam tools, additive/override layers, markers.
- Lesson: R6 has no elbows/knees, so it can't bend those joints; use R15 for expressive animation.
- Safety: a brand-new 0-star MCP server + plugin asks for API keys. Don't install it without reading the code; treat as an idea reference.

## APIs and patterns
- `Animator:LoadAnimation()`
- `AnimationTrack:GetMarkerReachedSignal()`
- Motor6D / Bone

## Snippet (written for this vault, not copied)
```lua
local track = humanoid.Animator:LoadAnimation(anim)
track:GetMarkerReachedSignal("Footstep"):Connect(playStep)
track:Play()
```

## Skills
- Skill - Animation
- Skill - AI-Assisted Dev
- Skill - Blender and Model Making

## Related
- [[Repo - Roblox-IK-R15 (Blender rig)]]

## In my existing vault
- Animator and AnimationTrack
- Animation Markers
- R6 and R15 Rigs
- Animation Priority

Back to Second Brain Home
