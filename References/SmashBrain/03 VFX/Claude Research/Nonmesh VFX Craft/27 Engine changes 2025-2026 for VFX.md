---
title: Engine changes 2025-2026 relevant to VFX
tags: [vfx, roblox, engine, changelog, 2025, 2026]
date: 2026-10-25
---
# Engine changes 2025-2026 relevant to VFX

## Purpose
Record which recent Roblox engine changes affect non-mesh VFX work, with how certain each one is, so Claude doesn't rely on outdated limits or invent features.

## Mechanism (own words): findings with evidence state
| Change | Evidence state | VFX impact |
|---|---|---|
| Highlight limit 31 → 255 per DataModel, live 2025-11-10; draw-call plus post-process cost | official rendering-team DevForum post, read | Highlights are viable for a few gameplay markers, but still not an aura substitute (owner rule) |
| `TextureContent` (Content type, asset URIs) on ParticleEmitter, alongside `Texture` | official reference snapshot 2026-10-17, read | scripts can assign Content values; assigning it updates Texture |
| Lighting `LightingStyle` (Realistic or Soft) and `PrioritizeLightingQuality`; write security later moved to RobloxScriptSecurity | official lighting docs read; version numbers from a third-party API mirror snippet | a place-level look decision; affects how LightInfluence > 0 particles and smoke sit in the scene |
| Lights outside the camera frustum stop rendering (version 690 release notes) | search-result snippet only | impact PointLights near screen edges may cut off; keep lights short and centred |
| `ColorGradingEffect` with TonemapperPreset Default or Retro | official docs snapshot, read | changes how additive cores clip; test the effects under the place's tonemapper |
| 2025 creator roadmap: voxel light-grid update on hold, light range limit delayed | official roadmap post, read | no new particle features to plan around |
| Community requests: particles in ViewportFrames, non-square particles, mesh particles, particle occlusion culling | DevForum requests, not commitments | don't assume these exist |

**No new ParticleEmitter, Beam or Trail properties** were found in 2025-26 official announcements in the sources reachable in this pass. The 2026-10-17 docs snapshot lists the same property set described in the [atlas](15%20ParticleEmitter%20property%20atlas.md).

## Roblox recipe: before relying on a limit
1. Check the live class page on create.roblox.com (not memory) for any property you plan to depend on.
2. Search DevForum Announcements for the class name plus the current year.
3. Record date and version in the hero or system note when a limit drives a design decision.

## Failure checklist
- Assuming the old 31-highlight cap or using Highlights as auras.
- Planning around mesh particles or ViewportFrame particles (not available per the sources found).
- Scripts changing LightingStyle at runtime.

## Sources
- [DevForum: Lights, Camera, More Highlights](https://devforum.roblox.com/t/lights-camera-more-highlights/4061534): read.
- Roblox ParticleEmitter reference (TextureContent), local import, commit 70a0110.
- [Roblox lighting docs](https://create.roblox.com/docs/environment/lighting): read.
- [robloxapi Lighting reference](https://robloxapi.github.io/ref-temp/class/Lighting.html) and [release notes 690](https://devforum.roblox.com/t/release-notes-for-690/3930113): search-result summaries.
- [Creator Roadmap 2025 Summer Update](https://devforum.roblox.com/t/creator-roadmap-2025-summer-update/3880746): read for rendering items.
- Roblox post-processing guide, local import (ColorGradingEffect).

## Evidence limits
The web-search budget ran out during this track, so the 2025-26 announcement sweep is incomplete. In particular, the 2026 release notes weren't reviewed one by one.

## Next test
Next session: read the DevForum release notes from 2025-07 to 2026-10 for ParticleEmitter, Beam, Trail, Attachment and post-processing entries, and update this table.

Related: [Track index](INDEX.md) · [Performance budget](25%20Performance%20budget%20and%20mobile%20limits.md) · [Lights, post-processing and camera effects](26%20Lights%20post-processing%20and%20camera%20effects.md)
