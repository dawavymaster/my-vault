---
title: Erosion and dissolve without shaders
tags: [vfx, erosion, dissolve, flipbook, roblox]
date: 2026-10-25
---
# Erosion and dissolve without shaders

## Purpose
Get the AAA "erosion" exit, where an effect breaks up and eats away instead of uniformly fading, in Roblox, which has no custom particle shaders or alpha-erosion parameter.

## Mechanism (own words)
In engines with shaders, erosion moves an alpha threshold through a noise texture so the shape breaks into holes and edges before vanishing. Riot's timing guidance asks for a dissipation phase where particles dissolve cleanly and the ground is restored. VFX Apprentice suggests layering noise and erosion maps with flipbooks to hide repetition. Roblox particles only expose uniform `Transparency` and `Size` over life, so you have to fake erosion:
1. **Bake it into the flipbook.** Draw the last 4-6 cells as the shape breaking apart; play OneShot.
2. **Split into fragments.** Hand off from one big sprite to many small ones at the moment of decay.
3. **Shrink and break the silhouette.** Size goes down while Rotation and RotSpeed vary, so the cluster separates.
4. **Darken toward black on additive layers.** With `LightEmission` 1, darker colours look more transparent, so a colour ramp to black dims the energy unevenly when combined with Transparency envelopes.
5. **Transparency envelopes.** NumberSequence keypoints can carry an envelope (random range per particle). An envelope on the late keys means particles in one burst vanish at different moments, which breaks up the uniform fade.

## Roblox recipe: two-stage dissolve for an energy burst
- **Stage A, body (0-0.3 s):** 1 emitter, `Emit(3)`, T_Puff energy flipbook 4x4 OneShot with the last 5 cells breaking apart, `Lifetime` 0.3, `LightEmission` 1, Color (0, white) → (0.3, hero hue) → (1, black).
- **Stage B, fragments (starting at 0.18 s):** separate emitter, `Emit(14)`, small T_Shard or dot textures, `Size` (0, 0.35) → (1, 0) with envelope 0.1, `Speed` 4-10, `Drag` 5, `Lifetime` (0.25, 0.5), Transparency (0, 0) → (0.6, 0.2 ± envelope 0.2) → (1, 1).
- **Optional residue:** a faint ground mark (normal blend, LightInfluence 1) that fades by 0.8 s. The owner wants craters and cracks to clear fast.

## Failure checklist
- One uniform alpha fade on a big sprite (reads as "turned down", not "dissolved").
- Fragments appear before the body starts breaking (sequence wrong).
- Darken-to-black used on a normal-blend layer, which leaves black blobs.
- The ground residue lingers more than about 1 s.

## Sources
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; dissipation and erosion stage.
- [VFX Apprentice: flipbooks](https://www.vfxapprentice.com/blog/what-are-flipbooks-in-games): read; noise and erosion layering.
- Roblox ParticleEmitter reference, local import (Color and LightEmission darkening, keypoint envelopes on Size and Transparency).
- Vault: [Teleport handoffs and honest dissolve illusions](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/05%20Teleport%20handoffs%20and%20honest%20dissolve%20illusions.md).

## Evidence limits
This is an original technique synthesis. Envelope behaviour on Transparency is documented, but its visual result hasn't been tested here.

## Next test
Compare a single fade versus the two-stage dissolve on the same burst. Record at normal speed and judge which reads as breaking apart.

Related: [Track index](INDEX.md) · [Flipbook authoring](07%20Flipbook%20authoring%20for%20Roblox.md) · [Timing](03%20Timing%20anticipation%20impact%20dissipation.md)
