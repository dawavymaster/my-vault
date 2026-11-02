---
title: Numerical motion checks for keyframe data
tags: [research, animation, r6, qa, metrics, claude]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Numerical motion checks for keyframe data

**Purpose:** give Claude concrete, computable checks to run on sampled R6 animation data before claiming a combat animation is clean. They are a supplement to watching it at normal speed, never a replacement (owner rule 2026-10-16: no visual completion claim from code execution).

## Mechanism

Most R6 combat defects leave numeric fingerprints in per-frame joint data:

- twitches are short sign reversals of angular velocity;
- skating is foot drift during planted intervals;
- "stiff" is synchronised peaks across joints;
- pops are single-frame angle jumps.

Sample the animation at 60 fps (or the project's rate). For each frame, record each joint's Transform (or evaluated part CFrames) plus the HRP, and compute the checks below. The vault's falsifiable repair benchmark (2026-10-17) defines acceptance gates. These checks are the measurement layer under it.

## The checks

| # | Check | Computation | Threshold (proposal) | Catches |
|---|---|---|---|---|
| C1 | Single-frame jump | Angle between the joint's rotation at f and f−1 | Limbs ≤45°, torso ≤30°, head ≤25° outside listed accents (hit snap, spot whip) | Pops ([10](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md)) |
| C2 | Reversal blip | Sign of angular velocity about the dominant axis flips and flips back within ≤3 frames with amplitude over 2° | Zero unless the interval is marked `overshoot`/`recoil` | Twitch, overshooting easing |
| C3 | Wrong-way spin | Cumulative yaw direction versus the intended spin direction | No reversal in a marked spin | Shortest-path flips ([23](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)) |
| C4 | Foot drift | World position of each foot's bottom centre during intervals the contact ledger marks as planted | Total ≤0.05 studs; per-frame ≤0.02 | Skating ([12](12%20Faking%20hip-shoulder%20separation.md), [14](14%20Rigid-leg%20reach%20geometry.md)) |
| C5 | Floor penetration and float | Lowest corner of each planted foot versus floor height | −0.05 to +0.03 studs | Floating or sinking |
| C6 | Kick body participation (owner standard) | Within [strike − 0.3 s, strike]: Δroot yaw or Δtorso pitch | ≥15° | Leg-raise kicks |
| C7 | Crouch splay (owner standard) | When root drop >0.6: hip roll per leg | ≤20° | Splits crouch |
| C8 | Peak order | Frame of peak angular speed for root, torso, striking arm | root ≤ torso ≤ arm (power strikes) | Statue or arm-only motion ([11](11%20Successive%20breaking%20across%20five%20joints.md)) |
| C9 | Peak before contact | Frame of the striking limb's peak speed versus the `Contact` marker | Peak in [contact − 3, contact] | Soft or late strikes ([03](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md)) |
| C10 | Contact sync | `Contact` marker time versus the server contact second | ±1 frame | Desync ([31](31%20Markers%20and%20hit-frame%20synchronization.md)) |
| C11 | Root offset return | RootJoint translation at the clip's end | ≤0.01 studs (unless handed off) | Snap at clip end ([15](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)) |
| C12 | Loop seam | Pose difference between the last and first frame of loops | ≤1° per joint | Loop pop |
| C13 | Dead hold | Runs where every joint moves under 0.2°/frame | ≤3 frames in gameplay; cinematic holds must be marked | "Dead holds" complaint |
| C14 | Fist-to-target gap | Distance from the fist end face to the target's surface at `Contact`, from the gameplay camera's projection | −0.2 to +0.3 studs | Air punches and sink-through |

**Reporting format:** for each failed check, report the joint, frame range, measured value, threshold and a one-line visible symptom. Mark checks as *not run* when data is unavailable. Never report "all clean" from C1–C14 alone; normal-speed playback review is still required for fluidity.

**Data sources:**

- **Roblox:** evaluate the KeyframeSequence offline, or sample the Motor6D Transforms during a playtest at RenderStepped.
- **Blender:** the `smash-animation-evidence` skill and the SmashProductionToolkit review tools (vault).
- **SMASH's pose modules:** decode the module data (see Animations 323).

## Failure checklist

- [ ] Claimed visual quality from numbers alone.
- [ ] Thresholds silently loosened to pass.
- [ ] Planted intervals not defined before C4 (cannot measure skating without a contact ledger).
- [ ] Sampled at 30 fps and missed 1-frame pops at 60.
- [ ] Ran checks on the source but not the exported or runtime candidate.

## Sources and what was read

- Owner thresholds: [R6 crouches and kicks owner standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).
- Vault: [A falsifiable R6 animation repair benchmark](../../R6%20Production/Mechanics/07%20A%20falsifiable%20R6%20animation%20repair%20benchmark.md), [Reducing animation keys by contact error](../../Development%20Studies/Animation%20and%20rigging/Reducing%20animation%20keys%20by%20contact%20error.md), [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).
- Thresholds C1–C3 and C13–C14 are original proposals derived from the research notes in this folder.

## Evidence limits and next exercise

No script implementing these checks was written or run in this pass. **Exercise:** implement C1, C2 and C4 as a small offline Python or Luau function over a CSV of per-frame joint angles and foot positions, with one assert-based self-test using synthetic data (a planted foot drifting 0.1 studs must fail C4). Then run it on one existing M1 export.

Related: [Index](INDEX.md) · [Fault tree](29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md) · [Prompt pack](P1%20Claude%20R6%20combat%20animation%20prompt%20pack.md) · [Readability](27%20Readability%20from%20the%20gameplay%20camera.md) · [Markers](31%20Markers%20and%20hit-frame%20synchronization.md)
