> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Animation

Character and object animation: Blender rigs, the Animation Editor, playing tracks from code.

## Key ideas
- Blender route: R15 IK rig (TK-DZ) + Nisky's advanced guide; export, upload, then play via Animator.
- Set priorities and use in-place loops for locomotion.
- Animation markers (`GetMarkerReachedSignal`) sync sounds/VFX to frames.
- Load animations through `Humanoid.Animator:LoadAnimation(anim)`; keep a reference to the track and `:Stop()` it.
- Animations must be owned by the experience owner (you or your group) or they won't play for others.

## How-to guides and references
- Guide - Tools and Combat Hitboxes
- Guide - Tweening UI
- Guide - Beam and Trail VFX

## Video lessons
- Video - Nisky Roblox Animation in Blender (Advanced 2026)

## Sources
- Gist - ImXirvin Movement Controller
- Repo - EasyMath
- Repo - NevermoreEngine
- Repo - Roblox creator-docs
- Repo - Roblox-IK-R15 (Blender rig)
- Repo - TweenPlus
- Repo - roblox-motion-tools

## Related skills
- [[Skill - Blender and Model Making]]
- [[Skill - VFX and Particles]]
- [[Skill - Player Movement and Character Controllers]]

## In my existing vault
- Animation, VFX and Audio
- Animation Editor
- Animator and AnimationTrack
- Animation Priority
- Animation Markers
- R6 and R15 Rigs
- IK Joint Constraints

Back to Second Brain Home
