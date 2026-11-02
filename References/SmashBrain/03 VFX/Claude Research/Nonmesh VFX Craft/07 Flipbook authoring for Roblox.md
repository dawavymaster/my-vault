---
title: Flipbook authoring for Roblox
tags: [vfx, flipbook, sprite-sheet, roblox, texture]
date: 2026-10-25
---
# Flipbook authoring for Roblox

## Purpose
Author animated particle textures (smoke puffs, fire licks, impact bursts, electric arcs) that play correctly in a Roblox ParticleEmitter and survive mobile memory limits.

## Mechanism (own words)
A flipbook is a grid of frames in one texture. The engine plays cells left to right, then top to bottom. VFX Apprentice's guidance:
- power-of-two frame counts and texture sizes;
- stylized games rarely exceed a 4x4 (16-frame) grid;
- 512x512 is common for top-down games and 1024 for larger effects;
- keep clear padding so frames aren't cropped;
- greyscale flipbooks tinted by the particle system are common;
- layering noise or erosion hides repetition.

Roblox specifics from the official docs:
- `FlipbookLayout` can be None, Grid2x2 (4 frames), Grid4x4 (16), Grid8x8 (64) or Custom (`FlipbookSizeX`/`FlipbookSizeY`).
- The texture size must be an exact multiple of the layout, or `FlipbookIncompatible` reports an error.
- `FlipbookFramerate` maxes out at **30 fps** and accepts a random range.
- `FlipbookMode`:
  - Loop.
  - **OneShot:** plays once over the particle's lifetime; framerate is ignored and set by lifetime divided by frame count.
  - PingPong.
  - Random: crossfades frames in random order.
- `FlipbookStartRandom` with framerate 0 gives each particle a random static frame, which is good for debris variety.
- `FlipbookBlendFrames` crossfades between frames instead of swapping.
- Leave spacing between frames, and more where mip filtering bleeds.
- Clients automatically **turn flipbooks off when low on memory** (likely on older phones). Use fewer unique flipbooks and smaller resolutions.

## Roblox recipe
| Use | Layout | Texture size | Cell | Mode | Settings |
|---|---|---|---|---|---|
| Impact burst (one-shot) | Grid4x4 | 512 | 128 | OneShot | `Lifetime` 0.25-0.35 → about 50-60 fps effective. Shorten to 8 frames (Custom 4x2) if too fast to read |
| Smoke puff | Grid4x4 | 512 or 1024 | 128/256 | OneShot | `Lifetime` 0.8-1.6, `FlipbookBlendFrames` true |
| Looping fire or aura licks | Grid4x4 | 512 | 128 | Loop | `FlipbookFramerate` 12-15 (anime "on twos" feel), StartRandom true |
| Debris variants | Grid2x2 | 256 | 128 | Loop with framerate 0 | StartRandom true → 4 shard shapes |
| Electric arc | Custom 4x2 | 512x256 | 128 | Random | framerate 20-30, BlendFrames false for snap |

Authoring steps:
1. Draw or render frames in greyscale on transparent. Keep the subject centred with the same registration in every cell so it doesn't jitter.
2. Leave at least 6-8 px of empty border per 128 px cell.
3. Check alpha edges on a mid-grey and a black background.
4. Pack with any atlas tool (VFX Apprentice mentions GlueIT), upload, then set the layout before judging.
5. For anime stepping use BlendFrames **false** and 12 fps. For soft smoke use BlendFrames **true**.
6. Note: OneShot on a burst ties playback speed to lifetime, so randomising Lifetime (0.25, 0.35) also randomises playback speed.

## Failure checklist
- Texture dimensions not an exact multiple of the grid (the error property is set).
- Frames bleed into neighbours at a distance (mip bleed). Add padding.
- The subject drifts between cells and visibly jitters.
- Uncapped Grid8x8 at 1024 for a minor effect (memory).
- Random mode used for a one-shot burst, so frames play out of order.
- The effect still needs to read when flipbooks are disabled on low memory. Make frame 0 a valid static image.

## Sources
- [VFX Apprentice: what are flipbooks](https://www.vfxapprentice.com/blog/what-are-flipbooks-in-games): read; grid, power-of-two, padding, sizes, greyscale.
- Roblox particle emitter guide and ParticleEmitter reference, local imports: `.../Documents/effects/particle-emitters.md` and `.../reference/engine/classes/ParticleEmitter.md` (layouts, 30 fps cap, modes, low-memory deactivation). Online: https://create.roblox.com/docs/effects/particle-emitters
- Vault: [Sixteen atlas cells and the duration they encode](../../Cinematic%20Atlas/Non-mesh%20VFX%20lab/Sixteen%20atlas%20cells%20and%20the%20duration%20they%20actually%20encode.md) and [Atlas integrity lab](../../Non-mesh%20Production/Expansion%2002/Lab/Atlas%20integrity%20and%20temporal%20sampling%20counterexamples.md).

## Evidence limits
OneShot's effective frame rate beyond the 30 fps cap hasn't been verified in engine. No flipbook was uploaded or played in this track.

## Next test
Upload one 4x4 numbered-frame test atlas, set OneShot with Lifetime 0.27, record at 60 fps and count which frames actually show.

Related: [Track index](INDEX.md) · [Erosion and dissolve without shaders](08%20Erosion%20and%20dissolve%20without%20shaders.md) · [Performance budget](25%20Performance%20budget%20and%20mobile%20limits.md)
