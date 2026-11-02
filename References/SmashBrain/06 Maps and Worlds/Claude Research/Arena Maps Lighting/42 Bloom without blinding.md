---
title: Bloom without blinding
tags: [roblox, lighting, bloom, post-processing, owner-rule, research, track-n]
date: 2026-10-25
---
# Bloom without blinding

## Purpose
Configure map-level `BloomEffect` so lights and emissives glow a little, while respecting the owner's rule: "No blinding white or heavy bloom. Nothing that blocks the screen."

## Mechanism (own words)
**What BloomEffect does**
- It simulates a camera looking at a bright light: colours above a brightness threshold bleed and glow.
- Roblox likens it to applying Neon to everything, including the sky.
- It works only when Enabled and parented to `Lighting` (everyone sees it) or the camera (one player sees it).
- Several BloomEffects stack, composing their effects together.
- Results vary with the graphics quality level.

**Properties**
- `Intensity`: how strongly the bloomed colours add to themselves.
- `Size`: the blur radius in pixels. 0 disables the bleed but keeps the colour change.
- `Threshold`: how bright a colour must be before it blooms. 1 means only pure white blooms; 0 means everything does. The engine works in HDR, so lights and emissives can go above 1, and thresholds above 1 bloom only very hot sources.

## Application to Smash Universe
**Owner constraint:** no blinding white or heavy bloom. The Batcave brief already turns this into numbers: Bloom Threshold ≥ 1.2, screen brightness ≤ 1.5, tinted neon whites.

**Map bloom preset (proposal):**

| Map key | Intensity | Size | Threshold | Notes |
|---|---|---|---|---|
| Light (Metropolis, Themyscira) | 0.25 | 18 | 1.6 | sunlit stone must never bloom; only chrome glints and the sun disc |
| Mid (Kahndaq) | 0.3 | 20 | 1.4 | fire cores bloom slightly |
| Dark (Gotham, Batcave) | 0.4 | 24 | 1.2 | lamps and signs glow; neon tinted, never pure white |
| Orbital | 0.3 | 20 | 1.5 | the Earth and sun mustn't flood the frame |

**Rules:**
1. **Exactly one map BloomEffect in Lighting**, tweened per map by the zone override. Stacking adds up.
2. **Hero VFX are designed against this bloom.** Don't add extra bloom to make effects pop. Effects should read through value and shape (track D). A temporary camera-parented bloom pulse for an ultimate is a VFX decision. It must be restored when the effect ends or is cancelled.
3. **Neon and emissive parts:** tint them (not pure white), and use SurfaceAppearance EmissiveStrength modestly ([47](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md)). If an emissive clamps to white, lower it rather than raising the threshold.
4. **Check at high quality.** Bloom can differ by quality level, and the owner usually plays at high quality, so judge there and confirm at low.
5. **Screens:** Metropolis ad screens at LightInfluence 0 and Brightness 2.4 must stay below the threshold in their bright pixels, or they halo.

## Failure checklist
- [ ] More than one map BloomEffect active.
- [ ] Threshold below 1 on a daytime map (stone blooms).
- [ ] White neon blooming into a halo.
- [ ] A VFX bloom pulse not restored after cancel.
- [ ] Ad screens or the Bat-Signal haloing.
- [ ] Bloom hiding character silhouettes near lights.

## Sources (what was read)
- Roblox, [BloomEffect API](https://create.roblox.com/docs/reference/engine/classes/BloomEffect): class and property descriptions.
- Roblox, [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects): Lighting vs Camera parenting.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (no blinding white or heavy bloom), [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) (Threshold ≥ 1.2), [Metropolis](../../SMASH%20Maps/Metropolis.md) (screen brightness), [D26 Lights, post-processing and camera effects](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/26%20Lights%20post-processing%20and%20camera%20effects.md).

## Evidence limits
- The preset values are proposals. HDR threshold behaviour above 1 is inferred from the docs and the Batcave brief, not measured.

## Next exercise
Screenshot each map at its proposed bloom settings with a white-costume dummy in front of the brightest light. Confirm no halo crosses the dummy's silhouette.

Related: [43 ColorCorrection and ColorGrading](43%20ColorCorrection%20and%20ColorGrading%20for%20map%20mood.md) · [44 SunRays and DepthOfField](44%20SunRays%20and%20DepthOfField%20in%20gameplay%20and%20cinematics.md) · [47 SurfaceAppearance PBR emissive](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md) · [INDEX](INDEX.md)
