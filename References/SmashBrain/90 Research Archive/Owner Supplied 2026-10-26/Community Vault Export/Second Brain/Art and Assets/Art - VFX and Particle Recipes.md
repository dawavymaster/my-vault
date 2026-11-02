> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, recipe]
created: 2026-10-23
---
# Art - VFX and Particle Recipes

**Use this for:** quick starting setups for common effects with `ParticleEmitter`, `Beam` and `Trail`. For Beam and Trail property walkthroughs and code, see Guide - Beam and Trail VFX. This note adds particles and recipes on top.

Back to [[Art and Assets Home]] · Related: Skill - VFX and Particles · Repo - Particle-UI-Module

## ParticleEmitter facts to remember
- **Rate:** up to **400 particles/sec per emitter (100/sec on mobile)**. Keep it as low as you can.
- **Lifetime:** in seconds, picked at random from a min–max range. Capped at **20 s**.
- **Speed:** studs/sec, applied along `EmissionDirection`. `Acceleration`, `Drag` and `VelocityInheritance` change particles that are already flying.
- **LightEmission:** 0 = normal blending, 1 = additive (glow). A grayscale texture with no alpha + LightEmission 1 hides the dark areas.
- **Transparency** (`NumberSequence`, 0 = solid, 1 = clear): fade in and out at the start and end to stop particles "popping".
- **Size** costs fill-rate. Big particles that cover lots of the screen are expensive on the GPU.
- **Squash** > 0 makes particles tall and thin (good for rain). **TimeScale** 0–1 slows the whole effect.
- **Flipbooks:** 2×2, 4×4, 8×8 or custom layouts (a 1024² 8×8 sheet = 64 frames). Leave transparent space between frames. `FlipbookMode` = Loop, OneShot, PingPong or Random. Clients that are low on memory may turn flipbooks off.
- Textures: `.png` with a transparent background works best.
- `ParticleEmitter:Emit(n)` shoots out *n* particles instantly (for bursts). `:Clear()` removes the live particles.
- With global wind on, particles follow the wind when `WindAffectsDrag = true` and `Drag > 0`.

## Recipes (starting values to tweak)
> [!tip] These are my suggested starting points, not official numbers. Only the limits above come from the docs.

**Rain (from the official example)**
1. Anchored Part above the area: `Transparency = 1`, `CanCollide = false`.
2. ParticleEmitter: `EmissionDirection = Bottom`, `Squash` around `3` (from the docs). Raise `Size` if the streaks get too thin.

**Hit spark burst**
- Emitter with `Rate = 0` and `Enabled` left on. Call `:Emit(15)` when something gets hit.
- Short `Lifetime` (0.2–0.4), high `Speed`, `SpreadAngle (180,180)`, `LightEmission = 1`, Transparency fading to 1.

**Campfire smoke**
- Low `Rate`, long `Lifetime` (3–5), Size growing over its life, Transparency 0.6 → 1, slight upward `Acceleration`, `LightEmission = 0`.

**Magic aura**
- Emitter inside the character's torso, `LockedToPart = true`, flipbook sparkle `Loop`, `LightEmission = 1`, small Size.

**Laser / lightning (Beam)**
- Two Attachments + Beam, `FaceCamera = true`, `LightEmission = 1`. Scroll the texture with `TextureSpeed`. For lightning, use more `Segments` and a jagged texture.

**Sword swing / dash streak (Trail)**
- Two Attachments inside the blade, short `Lifetime`, `WidthScale` tapering to 0. Call `Trail:Clear()` before turning it back on after a teleport.

## Performance
- Re-use the same textures. Unique flipbooks cost memory.
- Decals, textures and particles **don't batch well** and add draw calls (see [[Art - Asset Optimization]]).

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/effects/particle-emitters
- https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- https://create.roblox.com/docs/effects/beams
- https://create.roblox.com/docs/effects/trails
- https://create.roblox.com/docs/performance-optimization/improve
