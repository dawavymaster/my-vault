---
title: Lights, post-processing and camera effects
tags: [vfx, roblox, lighting, bloom, colorcorrection, highlight, camera]
date: 2026-10-25
---
# Lights, post-processing and camera effects

## Purpose
Use real light and camera tools as support layers for non-mesh effects: a flash that lights the floor, a bloom on the core, a shake on a slam. Do it without hijacking the scene or replacing the spatial effect.

## Mechanism (own words), official docs
- **PointLight / SpotLight:** particles don't light the world (LightEmission is blending only), so a brief PointLight sells contact on nearby surfaces. The basic VFX curriculum pairs a flare with a PointLight (Brightness 2, Range 36).
- **Post-processing:** Bloom, Blur, ColorCorrection, DepthOfField, SunRays and ColorGrading.
  - Parented to **Lighting**, they affect all players.
  - Parented to the **Camera**, they affect only that player, which is the right place for hit feedback.
  - Bloom Threshold sets which brightness blooms.
  - ColorCorrection has Brightness, Contrast, Saturation and TintColor.
  - ColorGrading has a TonemapperPreset (Default or Retro).
- **Lighting:** LightingStyle (Realistic or Soft) and PrioritizeLightingQuality exist. The robloxapi changelog shows their write security moved to RobloxScriptSecurity (version 691), so treat them as Studio settings, not runtime VFX levers.
- **Highlight:** the per-experience limit rose from 31 to 255 (2025-11-10). Each highlighted object costs a draw call, and a visible highlight adds post-processing cost. The owner replaced Green Lantern's outline with an aura (2026-10-17), so **don't use Highlight as an aura substitute**.

## Roblox recipe
**Impact light flash (T2+):** a PointLight at the contact attachment.
- Range 12-18, Color = hero hue, Shadows false.
- Brightness keyframes: 0 → 4 at 0.02 s → 0 at 0.15 s (tween Quad Out). Disable after.
- One light per effect at most. Skip for T1 hits.

**Beam glow on surroundings:** 2-3 PointLights spaced along a long beam (Range 10, Brightness 1.5), only in cinematics or ultimates.

**Camera shake (client, attacker and victim, plus nearby players at reduced strength):**
- Offset the camera CFrame per frame with decaying noise: amplitude A·(1 − t/d)², frequency 25-35 Hz.
- T1: A = 0 to 0.05 studs, d = 0.1 s.
- T2: A = 0.2, d = 0.18 s.
- Slam or ultimate: A = 0.5, d = 0.35 s.
- Rotational shake at most 0.6° in gameplay.

**FOV punch:** +3 to +5 FOV over 0.04 s, back over 0.2 s (heavy hits, ultimates).

**ColorCorrection pop:** see [impact frames](09%20Anime%20impact%20frames%20and%20screen%20punctuation.md). Always restore defaults on cancel.

**Bloom:** a project-wide setting, not per effect. Recommend Threshold about 0.9 so only cores bloom. Check the current place settings before changing anything (the change needs owner approval).

## Failure checklist
- A post-processing effect parented to Lighting for one player's hit (everyone sees it).
- PointLight left enabled or never destroyed (light leak).
- Many lights per hit (cost, and frustum-culling pops at screen edges).
- Highlight used to fake an aura or glow (owner rule; cost).
- Camera shake on every M1, or shake that moves the aim.
- Glow lights on characters in Gotham (owner: characters must not glow there).

## Sources
- Roblox post-processing guide, local import `.../Documents/environment/post-processing-effects.md`: Lighting versus Camera scope, effect list, ColorCorrection properties, ColorGrading presets. Online: https://create.roblox.com/docs/environment/post-processing-effects
- Roblox basic VFX curriculum, local import: PointLight Brightness 2, Range 36 with a flare.
- [Roblox lighting docs](https://create.roblox.com/docs/environment/lighting): read; LightingStyle, PrioritizeLightingQuality.
- [robloxapi Lighting reference](https://robloxapi.github.io/ref-temp/class/Lighting.html): search-result summary (versions 653/691 security change).
- [DevForum: Lights, Camera, More Highlights](https://devforum.roblox.com/t/lights-camera-more-highlights/4061534): read; 255 limit and costs.
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): read; camera shake and shift, target lighting, flashes.
- Vault: [Own screen feedback, lights and highlights without hijacking the scene](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/03%20Own%20screen%20feedback%20lights%20and%20highlights%20without%20hijacking%20the%20scene.md).

## Evidence limits
The shake amplitudes and light values are proposals. The LightingStyle security change is from a third-party API mirror.

## Next test
A/B a slam with and without the PointLight flash on a dark map and on a bright map. Record and judge whether the floor reads as hit.

Related: [Track index](INDEX.md) · [Blending, brightness and render order](18%20Blending%20brightness%20and%20render%20order.md) · [Engine changes 2025-2026](27%20Engine%20changes%202025-2026%20for%20VFX.md)
