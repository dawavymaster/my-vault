> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Flipbooks

> [!success] Checked 2026-10-22
> [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter). The page lists the enum values and does not publish defaults for these four properties.

`FlipbookLayout` is a `ParticleFlipbookLayout`:

- `None` turns the flipbook off and uses the texture as one static image for the particle's lifetime.
- `Grid2x2` is a 2 by 2 grid, a 4-frame animation.
- `Grid4x4` is a 4 by 4 grid, a 16-frame animation.
- `Grid8x8` is an 8 by 8 grid, a 64-frame animation.
- `Custom` uses `FlipbookSizeX` and `FlipbookSizeY`. The page does not publish a frame count for that grid.

`FlipbookMode` is a `ParticleFlipbookMode`:

- `Loop` plays every frame, then starts again at the first.
- `OneShot` plays once across the particle's lifetime. `FlipbookFramerate` does not apply. The rate is that lifetime divided evenly by the number of frames.
- `PingPong` plays from the first frame to the last, then back to the first, repeating for the lifetime.
- `Random` plays frames in a random order and blends from one frame to the next.

`FlipbookFramerate` is a [[NumberRange]] in frames per second. The two ends randomize the rate, and the page caps that rate at 30 frames per second. It does not publish a default range.

`FlipbookStartRandom` makes each particle begin on a random frame instead of the first. The page does not publish a default. With this on and the framerate at 0, each particle is one static frame chosen from the sheet.

## Links
[[ParticleEmitters]] · [[NumberRange]] · [[Building and Physics]]
