---
title: Blending, brightness and render order
tags: [vfx, roblox, lightemission, lightinfluence, zoffset, bloom]
date: 2026-10-25
---
# Blending, brightness and render order

## Purpose
Control how layers combine: additive glow versus solid smoke, how map lighting affects each layer, and which layer draws on top. Wrong blending is the main cause of "white blob" and "grey muddy" effects.

## Mechanism (own words), from the official reference
- **LightEmission:** 0 is normal alpha blending, 1 is additive. Additive layers brighten what's behind them, and darker colours look more transparent. It does **not** light the world; use a PointLight for that.
- **LightInfluence:** how much environment light tints the particle. 0 keeps full brightness in darkness; 1 goes black in darkness. Inserted from Studio it defaults to 1, from `Instance.new` to 0. Values outside 0-1 are undefined.
- **Brightness:** scales emitted light when LightInfluence is 0. Beams and Trails also have Brightness (default 1, range 0-10000), which applies when their LightInfluence is under 1.
- **ZOffset:** moves the rendered particle toward (+) or away from (−) the camera in studs without changing its screen size, so it controls which layer draws on top. Too negative hides it inside its parent. Beams have ZOffset too, which fixes Z-fighting between beams on the same attachments.
- **BloomEffect:** `Threshold` 1 = only pure white blooms, 0 = everything blooms.
- **Highlight** and post-processing are separate systems ([note 26](26%20Lights%20post-processing%20and%20camera%20effects.md)).

## Roblox recipe: standard layer stack for an energy hit
Order from back to front:
| Layer | LightEmission | LightInfluence | Brightness | ZOffset |
|---|---|---|---|---|
| Dust or smoke (world matter) | 0 | 0.8-1 | n/a | −0.5 |
| Shockwave ring | 0.7 | 0 | 1.5 | 0 |
| Sparks | 1 | 0 | 2 | 0.3 |
| Energy body | 1 | 0 | 2 | 0.6 |
| Core flash | 1 | 0 | 3-4 | 1.0 |

Always set LightInfluence explicitly in scripts because of the differing default.

**Night maps (Gotham):** energy layers with LightInfluence 0 stay bright, which is correct for the effect, but never parent glowing layers in a way that makes the **character** glow there (owner rule).

**Bloom interaction:** with Threshold around 0.9, only the core and sparks bloom. Lowering Threshold makes every additive layer bloom into mush.

## Failure checklist
- Every layer additive, so it blows out to white with no shape.
- Smoke additive (it looks like glowing fog).
- An energy layer with LightInfluence 1 that turns dull or black at night.
- Two beams on the same attachments flickering (use ZOffset 0.05 apart).
- A core hidden behind smoke because ZOffset isn't set.
- PointLights expected from LightEmission.

## Sources
- Roblox ParticleEmitter, Beam and Trail references, local imports: LightEmission, LightInfluence, Brightness and ZOffset text. Online: https://create.roblox.com/docs/reference/engine/classes/Beam
- Roblox basic visual effects curriculum, local import `.../tutorials/curriculums/core/building/create-basic-visual-effects.md`: flare with LightEmission 1, ZOffset 1, plus a PointLight (Brightness 2, Range 36); dust motes with ZOffset −5.
- [DevForum: Introduction to VFX particles (VisuallyFX, 2022)](https://devforum.roblox.com/t/introduction-to-vfx-particles/2068650): read; fire ZOffset 1 over smoke ZOffset 0 (community).
- BloomEffect reference, local import (Threshold).

## Evidence limits
The table values are proposals. How ZOffset interacts with transparent sorting across different emitters wasn't tested.

## Next test
Stack the five layers on one attachment and toggle each layer's ZOffset sign. Screenshot to confirm the draw order matches the table.

Related: [Track index](INDEX.md) · [Value and colour hierarchy](04%20Value%20and%20colour%20hierarchy.md) · [ParticleEmitter property atlas](15%20ParticleEmitter%20property%20atlas.md)
