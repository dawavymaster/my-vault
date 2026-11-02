---
title: Claude R6 combat animation prompt pack
tags: [research, animation, r6, prompts, claude, rubric]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Claude R6 combat animation prompt pack

**Purpose:** copy-paste prompts and self-review rubrics that turn this folder's research into a repeatable authoring loop when Claude keys R6 combat animation.

This pack sits **under** the vault's mandatory process: the reference-first workflow, the [R6 production directive](../../R6%20Production/Prompts/Claude%20R6%20animation%20production%20directive.md) and the current owner rules. It does not authorize live edits.

## How to use it

Run the prompts in order: P0 → P1 → P2 → P3 → P4, then R1–R3. Paste each with the task variables filled in. A step whose evidence is unavailable is reported as *not run*, never skipped silently.

---

### P0: Rules and rig contract

```
Before authoring, read: 99 Vault Administration/Rules/Owner preferences.md (animation sections, newest dated lines win),
02 R6 Animation/Development Studies/Animation and rigging/R6 crouches and kicks owner standard.md, and
02 R6 Animation/Claude Research/R6 Combat Animation/INDEX.md.
Write a 6-line rig contract for <HERO>:
 1. rig type and joint list actually present (Motor6D vs AnimationConstraint), body scale;
 2. authoring fps (default 60) and target playback path (Roblox track / SMASH pose module / Eclipse);
 3. server timings this move must hit (contact second, hitstun, cancel, hold caps) - quote the source;
 4. who owns the root (physics/HRP vs RootJoint offset) per phase;
 5. current rules that constrain it (G-only stun/knockdown, 0.35 s X/C/V hold cap and named exceptions,
    non-mesh VFX, hero's own dash look, Movement Pack 322 locomotion untouched);
 6. what I may change and what I must not.
```

### P1: Reference receipt

```
Open the specific reference media for <MOVE> (vault path + time range). Sample densely around
the action (<=0.033 s spacing for strikes). Record: preparation, direction of effort, dominant
support, contact frame, reaction, new stable state. Label each item observed / inferred / required
by owner. Write 3 takeaways and 1 thing not to copy. If no media is opened, say so and stop
before claiming reference fidelity.
```

### P2: Pose ledger (block before keys)

```
Produce a pose ledger table at 60 fps using the body-term convention in note 01:
columns F | t | phase | root(f,l,h) | torso yaw/pitch | head | R arm | L arm | R leg | L leg | support | event.
Requirements:
- phases: guard -> anticipation (opposite direction, 30-50% of release amplitude) -> release
  (peak angular speed in the 2-4 frames before contact) -> contact = first frame of max reach,
  held 2 f -> one explicit overshoot key -> settle into guard/next anticipation (never snap to idle);
- successive breaking: root/hips start 1-3 f before torso, torso before striking limb; head leads on intent;
- every torso yaw >12 deg with both feet planted uses the hip counter-yaw + pitch recipe (note 12)
  or a declared ball-pivot / step;
- legs obey rigid-leg geometry (note 14): stride 4 sin(theta), root drop 2(1-cos(theta));
- off-arm has a named job every frame (guard / pull / counterbalance / brace);
- rotations keyed <=90 deg apart (cumulative values);
- markers: Telegraph, Release, Contact, TrailOff, FootPlant, Recovered at the server-matched frames.
Use a ledger in this folder (L1-L8) as the template when one matches.
```

### P3: Key and ease

```
Key only the ledger poses first (blocking). Easing: InOut into anticipation, Linear/Quad-In into
contact, Constant/duplicate key for the 2 f hold, Out into the overshoot, InOut settle. No Elastic,
Bounce or Back on body joints. Max single-frame step: limbs 45, torso 30, head 25 deg except
listed accents. Then add in-betweens only where an arc or contact needs them.
```

### P4: Effects and feel layer (after the body passes)

```
Only after R1 passes body-only: add non-mesh carriers (Trail on limb attachments from Release to
Contact+2-4 f; impact flipbook at the contact attachment gated on server confirm; dust at real
foot/ground contacts). Propose client-only hitstop (M1 3-4 f, medium 5-6, finisher 7-9, cap 12;
ground shake lateral, air vertical) and camera trauma (M1 <=0.12, finisher 0.25, slam 0.4) as
presentation; never change server timers. Flag each as needing owner approval if new.
```

---

## R1: Body rubric (score each 0 / 1 / 2; any 0 = fail)

| # | Criterion | 2 = pass evidence |
|---|---|---|
| 1 | Intent reads with VFX off from the attacker, opponent and wide cameras | Flat-silhouette captures; the striking limb breaks the torso outline in ≥2 views |
| 2 | Anticipation opposite and smaller than the release | Ledger amplitudes, normal-speed view |
| 3 | Peak speed just before contact (C9) | Measured frame offset in [−3, 0] |
| 4 | Successive breaking (C8) | Peak order root ≤ torso ≤ limb |
| 5 | Feet obey the contact ledger (C4/C5) | Drift ≤0.05 studs; corners −0.05…+0.03 |
| 6 | No twitch (C1/C2/C3) | Zero unmarked reversals or over-limit steps |
| 7 | Kick/crouch owner checks (C6/C7) | ≥15° body participation; hip roll ≤20° |
| 8 | Contact hold and settle | 2 f hold, one overshoot, no snap to idle |
| 9 | Off-arm and head purposeful | Every frame labelled; head on target or spotting |
| 10 | Timing matches the server (C10) | Contact within ±1 frame of the server second |

## R2: Feel rubric (presentation)

| # | Criterion | Pass |
|---|---|---|
| 1 | Hitstop only on confirm, client-side, scaled by tier | Logs show server times unchanged |
| 2 | First flinch frame held during the freeze; 4 f blend after | Capture |
| 3 | Shake axis correct (ground lateral, air vertical); camera returns exactly | Offset under 0.001 after decay |
| 4 | Effects start at the body's real origin and contact; non-mesh only (except GL constructs) | Oblique and opponent views |
| 5 | Block, parry and hit distinguishable with sound muted | Viewer test |

## R3: Honest report template

```
Move / hero / files changed:
Rules read (with dates):
References opened (path, time range, sample spacing, review mode):
Ledger: attached / template used:
Checks C1-C14: pass / fail (value) / not run - for each:
Normal-speed playback reviewed: yes (views) / no:
Runtime (Studio play) tested: yes / no - what:
Known defects remaining:
Needs owner decision:
```

Do not write "perfect", "AAA", "fluid" or "fixed" without the matching evidence rows above.

## Negative prompt (always append)

```
Do not invent elbows, knees, wrists or a pelvis; do not scale or stretch parts; do not move server
timings, knockback, hitstun or grab caps; do not add stun/knockdown outside G; do not use mesh VFX
(except Green Lantern constructs); do not hide a weak pose with shake, flashes or particles; do not
smooth away snap with runtime filters; do not rework approved locomotion; do not claim review of
footage that was not opened.
```

## Failure checklist

- [ ] Skipped P0, so the rig or rules were assumed.
- [ ] Keyed before a ledger existed.
- [ ] Added VFX before R1 passed.
- [ ] Reported rubric scores without captures or measurements.

## Sources and what was read

This is a synthesis of every note in this folder, plus the vault's [directive](../../R6%20Production/Prompts/Claude%20R6%20animation%20production%20directive.md), [reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) and [owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md). External sources are cited in the individual notes.

## Evidence limits and next exercise

The prompts have not yet been tested on a real authoring task. **Exercise:** on the next authorised R6 animation task, run P0–P4 and R1–R3 verbatim. Record which steps produced useful decisions and which were noise, then revise this pack with a dated note.

Related: [Index](INDEX.md) · [Numerical checks](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md) · [Fault tree](29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md) · [Jab chain ledger](L1%20Pose%20ledger%20-%20jab%20chain.md) · [Claude authoring and critique prompt pack (2026-10-17)](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Claude%20authoring%20and%20critique%20prompt%20pack.md)
