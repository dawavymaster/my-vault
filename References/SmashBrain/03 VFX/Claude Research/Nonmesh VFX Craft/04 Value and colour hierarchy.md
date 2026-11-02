---
title: Value and colour hierarchy
tags: [vfx, principles, colour, value, readability]
date: 2026-10-25
---
# Value and colour hierarchy

## Purpose
Stop "everything glowing white" and keep effects readable against Roblox maps, characters and UI. Use this whenever you set `Color`, `Brightness`, `LightEmission` and Bloom.

## Mechanism (own words)
The League guide's colour rules:
- **Value range:** avoid pure black and pure white so effects don't merge with characters, maps or UI. Paint an effect's body in mid values and save the top value spike for the instant primary flash (contact core, explosion heart).
- **Illumination:** a local glow widens the value range without changing textures. A luminance gradient can show a projectile's direction and power, and a fading glow can show remaining duration.
- **Saturation ladder:** environment is muted, UI is controlled, VFX get the widest and highest saturation.
- **Dominant and submissive colour:** one hue owns the theme. Its complement appears only as small, desaturated accents. Two saturated opposites at equal weight make noise.
- **Conventions:** healing leans green, frost blue, gunpowder orange-red.

Genshin keeps elements readable in co-op by giving each element one strict, high-contrast colour family.

## Roblox recipe
**Colour ramp per layer.** Use a ColorSequence over the particle's life:
- Primary core: (0, near-white tinted toward the hero hue, e.g. RGB 255,245,220), (0.15, saturated hero hue), (1, darker hue).
- Additive layers (`LightEmission` 1): the docs say darker colours look more transparent when LightEmission > 0. So ramp the end colour toward black (0,0,0) and you get a free fade that stacks with Transparency.
- Normal-blend smoke (`LightEmission` 0): keep values mid-dark (RGB 60-140), never pure black. Use `LightInfluence` 0.6-1 so it sits in the map lighting.

**Value budget per effect:**
| Layer | Value (0-255 luminance) | Saturation |
|---|---|---|
| Core flash (frames 0-3) | 230-250 | low (near white) |
| Body / energy | 140-200 | high |
| Secondary (sparks, motes) | 100-170 | medium |
| Smoke / dust | 60-140 | low |

**Hero palettes (dominant / accent):**
- Superman: blue-white impact with a red accent under 10%.
- Superman-Prime gold: gold-amber with white specular glints.
- Green Lantern: green with a white core.
- Thor: blue-white lightning with a faint violet accent.
- Iron Man: orange-white repulsor with a cyan arc-reactor accent.
- Flash: yellow-orange streaks with a red accent.

Check every pairing against the hero's vault note.

**Bloom.** Bloom `Threshold` sets how bright a colour must be before it blooms (1 = only pure white, 0 = everything). A high threshold (0.9-0.95) lets only the core flash bloom, which enforces this hierarchy automatically.

## Failure checklist
- Every layer starts at pure white with `LightEmission` 1 and blows out to a white blob.
- Two saturated complementary colours at equal size.
- Smoke painted pure black, which reads as a hole.
- Effect colour matches the arena (green energy in a green park, for example).
- The effect is brighter than the UI health bar in the same screen region.

## Sources
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; value range, illumination, saturation, complementary ratio, conventions.
- [Genshin stylized VFX breakdown](https://www.vfxapprentice.com/blog/genshin-impact-stylized-vfx-breakdown): read; strict element colours.
- Roblox ParticleEmitter reference, local import: `08 Scripting and APIs/Development Encyclopedia/Official Roblox Reference/Documents/reference/engine/classes/ParticleEmitter.md` (Color: darker colours look more transparent when LightEmission > 0; online at https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter).
- BloomEffect reference, local import (Threshold semantics): https://create.roblox.com/docs/reference/engine/classes/BloomEffect

## Evidence limits
The luminance bands and hero palettes are proposals, not measured from footage in this track. Check the project's real Bloom settings before relying on threshold behaviour.

## Next test
Grab an impact frame from Studio, convert it to greyscale and confirm the core is the single brightest region and the smoke sits in mid values.

Related: [Track index](INDEX.md) · [Blending, brightness and render order](18%20Blending%20brightness%20and%20render%20order.md) · [Lights, post-processing and camera effects](26%20Lights%20post-processing%20and%20camera%20effects.md)
