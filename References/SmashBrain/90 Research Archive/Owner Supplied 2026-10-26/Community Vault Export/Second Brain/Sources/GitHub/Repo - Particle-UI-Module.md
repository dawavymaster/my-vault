> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/themwsama/Particle-UI-Module"
---
# Repo - Particle-UI-Module

**Source:** https://github.com/themwsama/Particle-UI-Module

## What it is
ParticleUI: a module that makes 2D particle effects **inside GUIs** (menus, HUDs) without 3D ParticleEmitters.

## Key concepts and lessons
- Textures and flipbooks, color sequences, size and transparency over life, speed/direction/acceleration, rotation/spin, burst or continuous, automatic cleanup.
- Use for shop sparkles, level-up bursts, button glows. Great 'juice' for UI.
- Keep particle counts low on mobile.

## APIs and patterns
- `ParticleUI.new(player, props)`
- ImageLabel + per-frame position/transparency updates

## Snippet (written for this vault, not copied)
```lua
local p = ParticleUI.new(player, { Texture = "Sparkle", Rate = 10, LifeTime = 0.6,
  Position = UDim2.fromScale(0.5, 0.5), Parent = gui })
```

## Skills
- Skill - VFX and Particles
- Skill - UI and GUI

## Related
- [[Repo - TweenPlus]]
- [[Repo - TopbarPlus]]

## In my existing vault
- Juice and Game Feel
- Particle Flipbooks
- Tweening UI

Back to Second Brain Home
