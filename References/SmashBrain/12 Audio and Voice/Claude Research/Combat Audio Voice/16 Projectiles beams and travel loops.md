---
title: Projectiles, beams and travel loops
tags: [research, audio, projectile, beam, spatial]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Projectiles, beams and travel loops

**Purpose:** give ranged attacks (repulsors, webs, arrows, heat vision, fireballs, energy beams) a launch, a travel identity and an end, with correct positions for every listener.

## Mechanism
A ranged attack has three sound events in two places:
1. **Launch** at the attacker (muzzle, hand, eyes).
2. **Travel** on the projectile itself: a short loop or a fly-by that moves with it. For a beam, a sustained hum along the beam, loudest near its source and its impact point.
3. **Impact or dissipation** at the end point.

Insomniac built Spider-Man's web shot first because players associate it with the hero, and it took six or seven major versions. The web family then branched into impact, electric, bomb, mine, wrap, yank and pull variants: one recognisable base, many functional versions. God of War's axe drove the rate and pitch of its spinning layers from distance, so the listener heard the axe approach.

For listeners other than the attacker, the travel sound is the most useful warning: a fireball heard approaching from behind is information.

## Application to Smash Universe
- **Launch:** 3D at the attacker's hand attachment. Self hears it 2D-ish (close emitter) to avoid panning jitter.
- **Travel:** an AudioEmitter on the projectile part (or the beam's end attachment) with its own AudioPlayer loop. Short projectiles (<0.4 s flight) skip the loop and use one fly-by one-shot.
- **Beams:** two emitters, one at the source, one at the impact point; the hum loops on both with the impact emitter adding crackle. Do not place one emitter at the beam midpoint (the sound appears to come from empty space).
- **Impact:** confirmed by the server; if the projectile misses, a quieter dissipation sound.
- **Distance:** projectile travel uses a tighter rolloff than impacts so far-away projectiles do not clutter ([41 Distance rolloff curves](41%20Distance%20rolloff%20curves%20for%20arenas.md)).
- **Cleanup:** travel loops stop when the projectile is destroyed, with a 50 ms fade.

## Failure checklist
- [ ] Travel loop on the camera instead of the projectile.
- [ ] Beam hum continues after the beam ends or after the caster dies.
- [ ] Every projectile has a long loop, including instant ones.
- [ ] Hit and miss sound the same.
- [ ] Web/repulsor base sound changes between variants so the hero stops being recognisable.

## Sources
- [A Sound Effect: Marvel's Spider-Man sound](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summary (web base plus functional variants; 200+ shots).
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary (distance-driven pitch and rate).
- [Roblox audio objects guide](https://create.roblox.com/docs/audio/objects): read (AudioEmitter position from parent; distance attenuation).
- Track D: [D33 Recipe energy beam](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/33%20Recipe%20energy%20beam.md).

## Evidence limits
Emitter layouts are proposals; the cost of many moving emitters on Roblox mobile was not measured.

## Next exercise
Build a test beam with source and impact emitters; walk a listener along the beam's side and check that the sound follows both ends rather than the middle.

Related: [Index](INDEX.md) · [14 Whoosh design](14%20Whoosh%20design%20for%20swings%20and%20dashes.md) · [53 Roblox modular audio graph](53%20Roblox%20modular%20audio%20graph.md) · [R1 Recipes](R1%20Recipes%20per%20move%20tier.md)
