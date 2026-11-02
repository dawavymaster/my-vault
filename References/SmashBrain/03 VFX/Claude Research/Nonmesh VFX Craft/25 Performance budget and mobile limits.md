---
title: Performance budget and mobile limits
tags: [vfx, roblox, performance, mobile, budget]
date: 2026-10-25
---
# Performance budget and mobile limits

## Purpose
Keep SMASH effects affordable on phones while preserving each move's read, and know which engine limits silently change what players see.

## Mechanism (own words): documented limits and costs
- **Rate cap:** a single emitter can produce up to 400 particles/s (100/s on mobile).
- **Lifetime cap:** 20 s.
- **Fill-rate:** the more screen pixels particles cover, the more GPU cost. Size matters, not just count.
- **Overdraw:** overlapping transparent layers re-render the same pixels. The League guide adds that even a few extra dissipation frames can drop frame rate on low-end machines.
- **Flipbooks:** cost memory, and clients **automatically disable flipbooks when low on memory** (likely on older phones).
- **Draw calls:** particles and decals don't batch well, and emitter property changes can be dramatic.
- **Quality levels:** particle visuals change with the device's graphics setting. Review at the lowest and highest Editor Quality Level.
- **Highlights:** each highlighted object is drawn separately (draw-call cost) and any visible highlight adds a post-processing cost (Roblox rendering team, 2025-11-10).
- **Lights:** release notes for version 690 reportedly stop rendering lights outside the camera frustum (search snippet; verify).

## Roblox recipe: SMASH budget (proposed, to be measured)
| Item | Desktop target | Mobile target |
|---|---|---|
| Live particles from one T1 hit | ≤ 40 | ≤ 20 |
| Live particles from one T2 effect | ≤ 120 | ≤ 60 |
| Simultaneous live particles, whole screen | ≤ 1500 | ≤ 600 |
| Max core sprite size at 15 studs from camera | 4 studs | 3 studs |
| Unique flipbook textures per hero | ≤ 3 (512²) | same, with a static fallback frame |
| Beams per effect | ≤ 6 | ≤ 3 |
| PointLights per effect | 1, under 0.3 s | 0-1 |
| Highlights on screen | avoid for VFX | avoid |

**Quality tiers (client decides):**
- **Full:** all layers.
- **Reduced:** multiply EmitCount by 0.5, drop secondary sparks and motes, keep core, direction streak and ring.
- **Minimal:** core + one direction cue only.

Read `UserSettings().GameSettings.SavedQualityLevel` or measure frame time to pick the tier. Treat this API choice as unverified until checked against the docs.

**Distance culling:** skip secondary layers for effects more than 120 studs from the camera; skip everything except the core beyond 250 studs.

## Failure checklist
- Judging cost by particle count only (fill-rate ignored).
- Big soft smoke sprites covering half the screen at close range.
- A move whose read is carried only by a flipbook (invisible when flipbooks are disabled).
- Per-frame property tweening on many emitters.
- No overlap test (5 players spamming at once).

## Sources
- Roblox particle emitter guide, local import: rate cap, lifetime cap, fill-rate, overdraw, flipbook low-memory deactivation, quality-level review. Online: https://create.roblox.com/docs/effects/particle-emitters
- Roblox performance guide, local import `.../performance-optimization/improve.md`: draw calls, emitter property changes, transparency overdraw, MicroProfiler tags.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; overdraw from lingering frames.
- [DevForum: Lights, Camera, More Highlights](https://devforum.roblox.com/t/lights-camera-more-highlights/4061534): read; 255 limit and its costs.
- [DevForum: release notes for 690](https://devforum.roblox.com/t/release-notes-for-690/3930113): search-result summary only (frustum light culling).
- Vault: [Measure non-mesh cost without erasing the attack](../../Non-mesh%20Production/Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md); [studio-performance-evidence skill](../../../../.claude/skills/studio-performance-evidence/SKILL.md) (project skill for matched captures).

## Evidence limits
All budget numbers are proposals. No device measurements were taken in this track. The quality-level API and the version 690 light change need verification.

## Next test
Matched capture: the same 4-player brawl on a mid-range phone and on desktop at Full versus Reduced tier. Compare frame time and confirm each move's read survives Reduced.

Related: [Track index](INDEX.md) · [Pooling, cleanup and lifecycle](24%20Pooling%20cleanup%20and%20lifecycle.md) · [Engine changes 2025-2026](27%20Engine%20changes%202025-2026%20for%20VFX.md)
