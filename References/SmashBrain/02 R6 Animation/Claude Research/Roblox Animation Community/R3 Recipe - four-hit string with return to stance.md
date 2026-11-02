---
title: "Recipe: four-hit string with return to stance"
tags: [research, animation, roblox, recipe, m1, combo, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: four-hit string with return to stance

**Purpose:** a four-clip M1 string built with the community rules ([29](29%20M1%20string%20community%20rules.md)) and the chaining rule ([30](30%20Chaining%20hits%20-%20end%20pose%20becomes%20next%20anticipation.md)), with exact timings, markers and hand-offs.

## Structure (60 fps)

| Hit | Arc | Anticipation | Strike | Hold | Cancel opens | Clip length | Hitstop |
|---|---|---|---|---|---|---|---|
| 1 | Right jab (straight) | 5 f | 3 f | 2 f | f12 | 24 f | 2 f |
| 2 | Left cross (straight, more torso) | 6 f | 3 f | 2 f | f13 | 26 f | 2 f |
| 3 | Right hook (horizontal arc) | 7 f | 4 f | 2 f | f15 | 30 f | 3 f |
| 4 | Finisher uppercut or kick (vertical arc) | 10 f | 4 f | 3 f | none | 40 f incl. return | 5 f |

Then the owner's **1.1 s post-string pause**: hold a readable recovery stance (breathing variant of [R1](R1%20Recipe%20-%20combat%20idle%20breathing%20loop.md)), not a freeze.

## Hand-off rules

1. Clip n+1 frame 0 = clip n pose at its `Cancel` marker (copy the keys).
2. Clip n+1's first 2-3 frames move toward its own anticipation (hook: torso yaws away 15-25°; uppercut: shoulder drops 20-30°, torso pitches back 5-10°).
3. Play n+1 with fade 0.03 s on input inside the window.
4. If input comes late (after return to guard), play a "from guard" variant.
5. Hit 4 ends within ~5° of stance on every joint.

## Markers

Each clip: `Hit` with its index at the contact frame, `Vfx` on/off around the strike, `Cancel` "open" (hits 1-3), `Sfx` at contact.

## Victim side

Hits 1-3: short flinch reactions ([R8](R8%20Recipe%20-%20hit%20reaction%20overlay%20on%20a%20moving%20victim.md)). Hit 4: stagger (short stun is owner-approved for M1); no knockdown (G-only).

## Failure checklist

- [ ] Two hits with the same arc.
- [ ] A hit starts from neutral guard during a fast chain.
- [ ] Hit 4 leaves the character off-stance.
- [ ] Post-string pause shown as a frozen pose.
- [ ] Finisher reaction is a knockdown.

## Sources and what was read

Assembled from this track's notes 21, 29, 30, 35, C2, C5 (DevForum 1044234, 1053791, 1057538, 1523778, 2460670) and the owner's preferences (1.1 s pause; M1 stun limits).

## Evidence limits

Timings are proposals in the owner's ranges; SMASH's current M1 frame data was not read.

## Next exercise

Compare this table with SMASH's live M1 timing data (read-only) and list differences for the owner.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [L1 jab chain](../R6%20Combat%20Animation/L1%20Pose%20ledger%20-%20jab%20chain.md) · [Graph state machines](21%20Animation%20Graph%20state%20machines%20for%20combo%20flow.md)
