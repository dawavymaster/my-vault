---
title: ColorCorrection and ColorGrading for map mood
tags: [roblox, lighting, colorcorrection, grading, post-processing, research, track-n]
date: 2026-10-25
---
# ColorCorrection and ColorGrading for map mood

## Purpose
Decide when to use map-level `ColorCorrectionEffect` and `ColorGradingEffect`, and how lightly. Post-processing grading is tempting as a quick fix for mood, but it recolours heroes and VFX along with the world.

## Mechanism (own words)
**ColorCorrectionEffect** adjusts the whole rendered image:
- `Brightness` shifts pixel brightness.
- `Contrast` changes the separation between darks and lights.
- `Saturation` changes colour intensity.
- `TintColor` scales the RGB channels.

The docs suggest it for environment mood and for player feedback, such as a red tint at low health. Parented to Lighting it applies to everyone; parented to the camera, to one player.

**ColorGradingEffect** has one main property, `TonemapperPreset`:
- `Default` is the post-2019 vivid, high-contrast look.
- `Retro` imitates pre-2019 Roblox with less saturation and contrast.

The docs suggest Retro plus lights capped at brightness 1.0 for a full old-Roblox look. It came out of the Compatibility lighting sunset.

**The Level Design Book** lists post-processing (colour correction, bloom, eye adaptation) as one layer of the many hacks that make up game lighting, best added after light sources are right.

## Application to Smash Universe
**Principle:** grade the **world through lights and materials**, not the final image. A ColorCorrection tint applies to heroes too, which breaks the owner rule that characters must not glow or be recoloured, and shifts hero signature colours (Superman's red and blue, GL green).

**Map-level ColorCorrection (proposal), small trims only:**

| Map | Brightness | Contrast | Saturation | TintColor |
|---|---|---|---|---|
| Metropolis | 0 | 0.05 | 0.05 | (255, 252, 248) |
| Gotham | -0.02 | 0.1 | -0.1 | (240, 245, 255) |
| Kahndaq | 0 | 0.05 | -0.08 | (255, 248, 238) |
| Watchtower | 0 | 0.08 | 0 | (248, 250, 255) |
| Themyscira | 0 (white marble needs no lift) | 0.04 | 0.03 | (255, 252, 246) |

Limits:
- |Saturation| ≤ 0.15.
- |Contrast| ≤ 0.15.
- Each tint channel ≥ 235, so the tint stays subtle.
- If a map needs more than this, the lighting pass is wrong ([36](36%20Lighting%20passes%20and%20D6%20strategies%20for%20arenas.md)).

**ColorGradingEffect:** keep `Default`. Retro would flatten SMASH's realistic-ish look and lower hero contrast.

**Camera-level feedback:** low-health tints, ultimate impact frames and KO flashes are camera-parented, short and restored on cancel. That's a VFX and UI concern (track D note 09 and D26).

**Lobby:** the Hall of Justice uses LobbyLighting188. Lobby grading must be fully restored when entering an arena and vice versa ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)).

## Failure checklist
- [ ] Heavy tint recolouring heroes.
- [ ] A map relying on Saturation -0.4 to look gritty.
- [ ] A camera-level effect not restored after an ultimate is cancelled.
- [ ] Two map-level ColorCorrections stacking.
- [ ] Retro tonemapper turned on accidentally.

## Sources (what was read)
- Roblox, [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects): ColorCorrection and ColorGrading sections.
- Roblox, [ColorCorrectionEffect API](https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect) and [ColorGradingEffect API](https://create.roblox.com/docs/reference/engine/classes/ColorGradingEffect).
- Roblox DevForum, [Compatibility Lighting becomes Retro Tone Mapping](https://devforum.roblox.com/t/compatibility-lighting-becomes-retro-tone-mapping-sunset-migration/3128560).
- The Level Design Book, [Lighting](https://book.leveldesignbook.com/process/lighting).
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [D09 impact frames](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/09%20Anime%20impact%20frames%20and%20screen%20punctuation.md).

## Evidence limits
- The trim values are proposals. Hero colour shift wasn't measured.

## Next exercise
Screenshot a Superman dummy on each map with and without the map ColorCorrection, and measure the hue shift of the red cape (target under 5 degrees).

Related: [42 Bloom without blinding](42%20Bloom%20without%20blinding.md) · [37 Unified Lighting](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md) · [50 Per-map lighting zones](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md) · [INDEX](INDEX.md)
