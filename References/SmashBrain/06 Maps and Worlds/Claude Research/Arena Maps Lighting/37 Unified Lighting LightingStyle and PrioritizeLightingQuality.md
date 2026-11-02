---
title: Unified Lighting - LightingStyle and PrioritizeLightingQuality
tags: [roblox, lighting, unified-lighting, 2025, research, track-n]
date: 2026-10-25
---
# Unified Lighting: LightingStyle and PrioritizeLightingQuality

## Purpose
Record the 2025 change to how Roblox lighting is configured. The old "Future / ShadowMap / Voxel" choice is gone from the workflow. SMASH notes, prompts and helpers that still say "set Technology to Future" are out of date.

## Mechanism (own words)
**Timeline**
- 2024-08: Roblox announced the sunset of **Compatibility** lighting. It's the same code path as Voxel but with a different tone curve and a brightness clamp on lights.
  - Places were migrated to Voxel plus a new **ColorGradingEffect** with `TonemapperPreset = Retro`.
  - Retro reproduces the pre-2019 look. The Default preset is the modern tonemapper.
- 2025-01-21: Roblox announced **Unified Lighting** in beta.
- 2025-07-23: Unified Lighting became fully live.

**What changed.** Unified Lighting replaces `Lighting.Technology` with two properties:
- **`LightingStyle`**:
  - `Realistic`: high-fidelity lighting with detailed shadows and shading.
  - `Soft`: flatter lighting, diffuse shadows, lower lit/shadow contrast, often non-directional. The best match for the classic Roblox look.
- **`PrioritizeLightingQuality`**:
  - Enabled: when quality must drop, keep lighting quality and cut other things (draw distance) first.
  - Disabled: drop lighting quality first.

**Automatic mapping of old places**

| Old Technology | LightingStyle | PrioritizeLightingQuality |
|---|---|---|
| Future | Realistic | Enabled |
| ShadowMap | Soft | Enabled |
| Voxel | Soft | Disabled |

**Other details**
- The shadowing path depends on both properties. Soft with the priority enabled uses shadow maps rather than voxel lighting.
- `ShadowSoftness` only applies with Realistic. A beta bug report notes it is hidden under Soft.
- The `Technology` property is marked deprecated and non-scriptable.
- The announcement says the new properties aren't scriptable either. The docs say LightingStyle is set in the Properties window.
- The Roblox core tutorial now states Studio defaults to **Soft** and tells creators to switch to **Realistic** so local lights cast precise shadows.
- The API reference history (robloxapi) lists LightingStyle and PrioritizeLightingQuality as added in client version 691.

## Application to Smash Universe
- **Use `LightingStyle = Realistic` and `PrioritizeLightingQuality = true` for SMASH.** This is the old "Future" equivalent. SMASH maps rely on local lights (Gotham lamps, Batcave shafts, Kahndaq braziers) and the owner's "realistic-ish" direction. Set it once in Studio's Properties window; scripts can't change it per map.
- Because it's a global, place-wide setting, **every map shares one style**. Per-map mood must come from scriptable properties (Ambient, Brightness, Exposure, ColorShift, ClockTime, Atmosphere, post-effects); see [50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md).
- PrioritizeLightingQuality true means low-end phones lose draw distance before lighting. That conflicts somewhat with the owner's "everything stays loaded, even far away" rule. Test both settings on a low-end device and record which matters more to the owner. This is an open question.
- Update helper prompts: replace "Technology = Future" with "LightingStyle = Realistic, PrioritizeLightingQuality = true (Studio Properties only)".
- `ColorGradingEffect` with `Retro` is a stylistic option. For SMASH's realistic-ish target, keep `Default`.

## Failure checklist
- [ ] A prompt or script tries to set `Lighting.Technology` or `LightingStyle` at runtime (it will fail or be ignored).
- [ ] ShadowSoftness tuned while the style is Soft (no effect).
- [ ] A new place left at the default Soft, so local lights look flat.
- [ ] Per-map moods attempted by switching LightingStyle.
- [ ] Assuming Compatibility still exists.

## Sources (what was read)
- Roblox DevForum: [Let There Be (Unified) Light! Unified Lighting is Fully Live](https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512), official announcement, first post read (created 2025-01-21, update 2025-07-23).
- Roblox DevForum: [Compatibility Lighting becomes Retro Tone Mapping](https://devforum.roblox.com/t/compatibility-lighting-becomes-retro-tone-mapping-sunset-migration/3128560), official, first post read.
- Roblox docs (creator-docs source): [Global lighting](https://create.roblox.com/docs/environment/lighting) (Appearance section), [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting) (LightingStyle, Technology deprecation), [Customize global lighting tutorial](https://create.roblox.com/docs/tutorials/curriculums/core/building/customize-global-lighting) (Soft default, switch to Realistic), [Light sources](https://create.roblox.com/docs/effects/light-sources).
- [robloxapi ref-temp Lighting](https://robloxapi.github.io/ref-temp/class/Lighting.html): version tags (691).
- Search-result leads, not read: DevForum threads on games looking darker after migration, Realistic not working when published, and LightingStyle flipping to Soft in game.

## Evidence limits
- The live SMASH place's current LightingStyle wasn't checked.
- The community bug reports are unverified.

## Next exercise
In a later Studio session (read-only), read `Lighting.LightingStyle` and `PrioritizeLightingQuality` from the place and record them in [Map placement and loading](../../SMASH%20Maps/Map%20placement%20and%20loading.md).

Related: [38 Lighting service properties](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md) · [43 ColorCorrection and ColorGrading](43%20ColorCorrection%20and%20ColorGrading%20for%20map%20mood.md) · [D26 Lights, post-processing and camera effects](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/26%20Lights%20post-processing%20and%20camera%20effects.md) · [INDEX](INDEX.md)
