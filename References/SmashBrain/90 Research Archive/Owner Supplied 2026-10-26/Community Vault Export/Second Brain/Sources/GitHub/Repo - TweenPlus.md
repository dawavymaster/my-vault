> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/AlexanderLindholt/TweenPlus"
---
# Repo - TweenPlus

**Source:** https://github.com/AlexanderLindholt/TweenPlus

## What it is
Tween+ is an open-source tweening library that does everything TweenService does plus more. Docs on GitBook, DevForum thread 3599638.

## Key concepts and lessons
- Networked tweening: tween once on the server, smooth on all clients without lag.
- Bézier curves, attributes, sequences/ranges/strings, Pivot and Scale tweening.
- Custom easing functions, Oklab color interpolation (nicer color fades), frame rate limit.

## APIs and patterns
- TweenService:Create (baseline)
- Model:PivotTo / ScaleTo

## Snippet (written for this vault, not copied)
```lua
local t = TweenService:Create(part, TweenInfo.new(0.4, Enum.EasingStyle.Back), { Size = part.Size * 1.2 })
t:Play()
```

## Skills
- Skill - Animation
- Skill - UI and GUI
- Skill - Performance

## Related
- [[Repo - EasyMath]]
- [[Repo - Particle-UI-Module]]

## In my existing vault
- TweenService
- Tweening UI
- Juice and Game Feel

Back to Second Brain Home
