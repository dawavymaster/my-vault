---
title: "Walk and run personality on the BZ1 base"
tags: [research, animation, locomotion, walk, run, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Walk and run personality on the BZ1 base

**Purpose:** the owner's 2026-10-21 rule makes the purchased BZ1 Movement Animation Pack the default walk and run. Stylised heroes are "reworked but completely based off" it, and fliers stay unchanged. This note gives Claude a vocabulary for walk/run personality that **respects that base**, mostly for cutscene walk-ins and for future authorised stylised variants.

## Mechanism (own words)

Classic walk construction (Richard Williams's contact method, as summarised by AnimSchool, Pluralsight and others) uses four poses per step: **contact, down, passing, up**. The opposite side mirrors them, giving 8 poses per cycle. In detail:
- **Down** is the lowest point, just after contact, where the weight lands. **Up** is the highest point, where the body pushes off.
- Personality comes from mood first. Mood sets posture, speed and stride length. Attitude shows mostly in the **hips, arms and posture**.
- Common faults: sliding feet after contact, a stiff body without overlap, and even timing (every part moving in sync).
- Hip rotation and shoulder rotation oppose each other as weight shifts.

A **run** differs by having a flight phase with no foot down, a stronger forward lean, a bigger vertical range and arms pumping, not swinging.

## R6 translation: personality channels without breaking BZ1

The 322 revision plays the BZ1 Run/Sprint *exactly* (40 keys, 1.0× speed, cycle 2/3 s) and **removes all overlays while running**, except prop heroes' arms, Gojo's pocket arms and the stylised upper-body layer. So personality work must live in:

1. **Walk-ins in cutscenes** (separately authored takes, not the gameplay walk).
2. **Stylised heroes' approved upper-body layer** (arms and head), only where the 322 notes keep it.
3. **Future variants**, only with owner approval.

**Personality dials (for cutscene walks; values relative to a neutral authored walk):**

| Dial | Confident / heroic | Sneaky / predatory | Tired / hurt | Cocky / showman |
|---|---|---|---|---|
| Torso pitch | −2 to −4° (chest up) | +8 to +12° | +10 to +18° | −4 to −6°, with yaw sway ±6° |
| Bob (down–up range) | 0.10–0.15 studs | 0.03–0.06 (smooth, gliding) | 0.15–0.2, heavy down | 0.15–0.2 bouncy *up* |
| Stride (hip pitch range) | ±25–30° | ±15–20°, slow | ±12–18°, uneven left/right | ±30–35° |
| Arm swing (shoulder pitch) | ±25–35°, relaxed | ±5–10° or held in guard | ±5–10°, one arm hangs | ±35–45°, wide (abduct 10–15°) |
| Head | Level, steady | Down 8–12°, scanning yaw ±20° | Down 15–25°, lags 3–4 frames | Up 5°, turns to the "crowd" |
| Timing | Even, 1.0–1.1 s per cycle | Long contacts, 1.3–1.6 s | Irregular, a hitch on one side | Snappier up, 0.9–1.0 s |

**Walk vs run must look clearly different** (owner rule, kept since 2026-10-10): in authored cutscene locomotion, a run needs (a) a flight phase where the root is above the contact height by 0.1–0.25 studs with both feet off, (b) a torso lean of 10–20° forward, and (c) arms pumping (shoulder pitch ±50–70°) instead of swinging.

## Failure checklist

- [ ] Does any proposal add overlays to the BZ1 run in gameplay? Not allowed per 322x.
- [ ] Are fliers' animations untouched?
- [ ] In a cutscene walk, does the root stride speed match world travel (see [foot planting arithmetic](20%20Foot%20planting%20and%20slide%20arithmetic.md))?
- [ ] Is the walk distinguishable from the run in silhouette (flight phase, lean, arm pump)?
- [ ] Do personality dials match the hero's psychological gesture and rhythm?
- [ ] No twinning: left and right are offset in timing by 1–2 frames on secondary parts.

## Sources and what was read

- AnimSchool blog walk-cycle notes: https://blog.animschool.edu/?p=588. Search summary.
- Pluralsight, "12 Steps to a Great Walk Cycle Animation": https://www.pluralsight.com/blog/tutorials/12-steps-walk-cycle-animation. Search summary.
- Animost, "Tips for animating walk cycles": https://animost.com/tutorials/tips-for-animating-walk-cycles/. Search summary.
- Faber, *Animator's Survival Kit: Walks* listing (chapters: passing position, weight, tempo): https://www.faber.co.uk/product/9780571358410-the-animators-survival-kit-walks/. Listing only.
- Vault: [Movement pack 322](../../Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) and [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md). Read.

## Evidence limits

The dial values are original proposals and have not been measured against BZ1's actual curves. Before authoring, inspect the BZ1 pack's own root bob and arm amplitude so cutscene walks sit consistently next to gameplay motion. No live change is authorised.

## Next exercise

Read BZ1's Stylized Run 1 key data from the stored animation (read-only) and tabulate its root bob, hip range and arm range. Use those numbers to calibrate the "confident" column, so cutscene walk-ins match the game's base.

Related: [Track B index](INDEX.md) · [Starts stops and pivots](21%20Starts%20stops%20and%20pivots%20in%20cutscene%20locomotion.md) · [Psychological gesture](04%20Psychological%20gesture%20and%20character%20rhythm.md) · [Movement pack 322](../../Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md)
