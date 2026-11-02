---
title: "Stage dim and abstract space during supers"
tags: [research, cinematography, super-move, lighting, abstract-space, claude-campaign, track-j]
date: 2026-10-25
---

# Stage dim and abstract space during supers

**Purpose:** document the fighting-game device of darkening or replacing the background during a super, and turn it into a Roblox recipe that keeps the arena intact.

## Mechanism (own words)

Measured in the vault's official footage:
- **Tekken 8 Steve Rage Art** (`Zc-yMi05vBA`, about 97.5 to 108.4 s): the moment the super starts, the arena stays but goes dark and blue-violet, with starfield specks and HUD-like rings. The hero is lit hard against it. The whole Rage Art plays in this dimmed stage, then normal lighting returns when the camera drops back to the fight line.
- **Injustice 2 Flash super** (`XUjNuGvtyz8`, 55.3 s and 58.3 s): a blue speed-force tunnel of radial lines replaces the world twice and acts as the "corridor" between time-travel locations.
- **Injustice 2 Doctor Fate super** (`Ix6TGSFEkSo`, 59.1 s): activation against gold vertical light rays filling the background.
- **Marvel Rivals trailer** roll call (about 77 to 101 s): each hero card sits on a flat colour field with huge name typography. This is a 2D abstract space as a presentation layer.
- **Guilty Gear "superflash"** (Dustloop, community wiki): Overdrives freeze the game while the character poses or a cut-in plays.

Why it works:
1. **Figure-ground.** The hero becomes the only lit thing, so the pose reads instantly.
2. **A time-out signal.** A dimmed world tells players "this is a cinematic, you aren't missing gameplay".
3. **A geography reset.** In an abstract space the axis and props don't matter, so the director can use any angle and return cleanly.
4. **Cheap.** No new set is needed.

## Recipe for Roblox (local, client-side, owner-safe)
- At activation, tween a cutscene-owned `ColorCorrectionEffect` (Brightness −0.25 to −0.4, Saturation −0.5, TintColor towards the hero's complementary colour) over 6 to 10 frames. Pair it with `Lighting.ExposureCompensation` lowered slightly, saving and restoring the original value.
- Light the hero with a `PointLight` or `SpotLight` parented to the cosmetic double, in the element colour (key), plus a rim light from behind.
- Add an abstract-space layer: a large inverted sphere or skybox swap is mesh/environment and belongs to the set, while non-mesh speed lines (Beams or ParticleEmitters locked to the camera) and drifting motes provide motion.
- Return: reverse the tween over 6 to 10 frames during the final drop back to the fight line, so the light change *coincides* with the return cut.

SMASH's CineSet132 already "owns lighting while on screen" for remote sets ([Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)). The stage dim is the in-arena equivalent.

## Application to Smash Universe
- Every hero gets a **signature abstract treatment** in their colour: Atrocitus red rage haze, Lantern green grid, Strange's orange mandala sparks, Panther's violet kinetic veins.
- Use the dim for the **middle** of the cutscene. The start and end should be in the real arena so players stay oriented.
- Keep owner rules: no blinding white, colour matches element, effects clear fast.

## Failure checklist
- [ ] Lighting not restored after the cutscene (a gameplay-breaking bug).
- [ ] Other players' screens affected (it must be local to viewers of the cinematic).
- [ ] Dim so dark that the victim disappears, so they need a rim light too.
- [ ] Abstract space used for the whole cutscene, so the arena never appears and spatial payoff is lost.
- [ ] Bloom raised to make the hero glow (owner rejects heavy bloom).

## Sources (what was read)
- Vault official media, sampled frames: Tekken 8 Steve reveal trailer (Bandai Namco), Injustice 2 Flash and Dr. Fate character trailers (WB Games), Marvel Rivals announcement trailer (Marvel/NetEase). Sheets: [Tekken Rage Art frames](Media/Tekken8%20Steve%20Rage%20Art%20frames%2097-109s.jpg), [Flash super frames](Media/Injustice2%20Flash%20super%20frames%2050.5-62.5s.jpg).
- Dustloop GGST Mechanics (super freeze description): https://www.dustloop.com/w/GGST/Mechanics (community wiki).
- Roblox free-camera doc's list of post-processing effects (ColorCorrection, Bloom, Blur, and others): https://create.roblox.com/docs/workspace/camera/free-camera (official).

## Evidence limits
These are visual readings from frames. How each game actually implements the dim (post-process vs light rig) is unknown.

## Next exercise
Build a 0.3-second stage-dim in and out on a test arena with one hero light, and check the restore with an interruption (note 56).

Related: [Anatomy of a super](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [Local post-processing without leaking into gameplay](../../Development%20Studies/Cinematography/Local%20post-processing%20without%20leaking%20into%20gameplay.md) · [Tekken 8 Rage Art](25%20Tekken%208%20Steve%20Rage%20Art%20shot%20by%20shot.md) · [INDEX](INDEX.md)
