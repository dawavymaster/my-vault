---
title: Whoosh design for swings and dashes
tags: [research, audio, whoosh, swing, dash]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Whoosh design for swings and dashes

**Purpose:** make swings, kicks, dashes and fly-bys tell the player speed, size and direction, and line up with the animation's arc.

## Mechanism
A whoosh is air moving past a listener. Three properties carry information:
- **Envelope shape:** a whoosh rises, peaks and falls. The peak should sit where the limb is moving fastest, which in a punch is just before contact. A whoosh that peaks after contact sounds late.
- **Pitch contour:** an object coming toward you rises in pitch, one going away falls (the Doppler idea). A short upward sweep reads as "incoming", a downward one as "passing".
- **Spectrum and length:** small fast objects (a jab, a claw) are short and bright; large slow ones (a hammer, a giant arm) are long, dark and breathy.

Insomniac added wind elements and quick cloth swishes to Spider-Man's combat to convey velocity rather than weight. God of War's axe throw and recall used layered one-shots in looping random containers whose trigger rate and pitch follow the axe's distance, with the long "sweetener" layers seeked so their peak lands exactly on the catch. That is the professional version of "peak at the important frame".

## Application to Smash Universe
- **M1 whooshes:** 120-250 ms, peak 20-40 ms before the active frame. Use Track A markers ([A31 Markers and hit-frame synchronization](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/31%20Markers%20and%20hit-frame%20synchronization.md)) to start the whoosh at `activeFrame - peakOffset`.
- **Heavy swings / finisher:** 300-500 ms, darker, peak on the active frame.
- **Spins (A23):** one whoosh per revolution, alternating two variants, rising slightly in pitch per revolution if the spin accelerates.
- **Dash:** a short burst with a sharp start and a falling tail; heavy heroes add a ground scuff, speedsters a high "zip".
- **Fly-by (another player passes close):** only for flying heroes at speed; a 3D whoosh on the passing player with a downward pitch contour.

Whooshes are predicted sounds: they play on the attacker's client at once and on others when the move-start replicates ([11 Audio sync](11%20Audio%20sync%20with%20hitstop%20and%20confirmation.md)). A whiff is *only* the whoosh.

## Failure checklist
- [ ] Whoosh peak after the contact frame.
- [ ] Same whoosh length for a jab and a hammer swing.
- [ ] Whoosh louder than the impact (whiffs sound like hits).
- [ ] Spin whooshes not matched to revolutions.
- [ ] Every whoosh uses the same file (no variants).

## Sources
- [A Sound Effect: Marvel's Spider-Man sound](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summary (wind and cloth for velocity).
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary (distance-driven rate and pitch, seeked sweetener peaking on the catch).
- Track A notes on markers and spins (vault).

## Evidence limits
Durations and peak offsets are proposals. The Doppler description is general acoustics, not a cited game spec.

## Next exercise
For one hero's M1-1, find the active frame from the animation markers and render two versions of the whoosh: peak 0 ms and peak 30 ms before contact. Compare at normal speed.

Related: [Index](INDEX.md) · [15 Charge-up loops](15%20Charge-up%20loops%20and%20releases.md) · [18 Traversal flight and glide](18%20Traversal%20flight%20and%20glide%20audio.md) · [R1 Recipes](R1%20Recipes%20per%20move%20tier.md)
