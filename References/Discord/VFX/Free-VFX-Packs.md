---
title: "Free VFX Packs (die)"
created: 2026-11-02
type: reference
status: reference
source: "Discord · millionaires club · #vfx"
author: "die - vault in bio"
tags:
  - reference
  - vfx
  - assets
  - discord
---

# Free VFX Packs (die)

> [!summary] TL;DR
> Three free, editable asset packs posted in #vfx: a crate-opening system, ability VFX and weather VFX. The files are in `attachments/`.

> [!warning] Third-party files: inspect before use
> Scanned 2026-11-02 (decompressed and grepped for `require(<id>)`, `getfenv`, `loadstring` calls, obfuscated strings and webhooks). **No suspicious code found.** Still open them in a blank place first and check every Script before copying anything into the game.

## 📦 Crate System
- Source: https://discord.com/channels/1553505173136081030/1556511512779038720
- 3 crates (Wooden, Steel Neon, Legendary Holo), opening animations, neon details, editable rewards.
- File: `attachments/crate-system.rbxl` (place file; `*.rbxl` is gitignored)
- Scan: animations, meshes, UI and effects. **Contains no Script objects**, despite the original file name "Crate Scripted". You write the opening logic yourself.

## ⚡ Ability VFX Pack
- Source: https://discord.com/channels/1553505173136081030/1556511059572039762
- Crimson VFX, fire explosion, purple/blue mega effect. Editable colors and effects.
- File: `attachments/ability-vfx-pack.rbxl` (place file; gitignored)
- Scan: ParticleEmitters, Beams, Attachments, MeshParts and 1 `Script`. The Script is a harmless demo loop (`while wait(3.3)`, calls `:Emit(EmitCount)` on every emitter). Delete it when you copy the effects; it uses the banned `wait` (CLAUDE.md §2).

## 🌦️ Weather VFX Pack
- Source: https://discord.com/channels/1553505173136081030/1556510038091370618
- 5 weather effects, editable.
- File: [[References/Discord/VFX/attachments/weather-vfx-pack.rbxm]] (model file)
- Scan: Model, Part, Attachment, Beam, ParticleEmitter. **No scripts.**

## Preview clips (gitignored)
- Crate: ![[References/Discord/VFX/attachments/crate-system_preview.mov]]
- Ability: ![[References/Discord/VFX/attachments/ability-pack_preview-1.mp4]] ![[References/Discord/VFX/attachments/ability-pack_preview-2.mp4]] ![[References/Discord/VFX/attachments/ability-pack_preview-3.mp4]]
- Weather: ![[References/Discord/VFX/attachments/weather-pack_preview.mp4]]
