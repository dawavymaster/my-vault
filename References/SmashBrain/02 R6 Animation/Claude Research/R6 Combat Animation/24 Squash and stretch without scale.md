---
title: Squash and stretch on R6 without scaling parts
tags: [research, animation, r6, squash-stretch, elasticity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Squash and stretch on R6 without scaling parts

**Purpose:** deliver the owner's 2026-10-25 request for "squash/stretch within R6" and "elasticity" using pose compression and extension, since R6 parts cannot and must not be rescaled.

## Mechanism

Squash and stretch communicates mass and flexibility: a body compresses before a jump or on impact and elongates when moving fast. Arc System Works reportedly keyed bone scale by hand and deformed meshes per keyframe in Guilty Gear Xrd (talk summary), but that depends on a 500-bone rig. R6 has none of that. Motor6D Transform is a CFrame (rotation plus translation, no scale). The owner also requires the slim blocky R6 body unchanged.

So on R6, squash and stretch become **silhouette compression and extension**: changes in the character's overall height and width made by root height, leg spread, torso pitch and arm position.

## R6 translation: the compression vocabulary

| Effect | R6 controls | Typical values |
|---|---|---|
| **Squash** (load, landing) | Root drop, legs splayed fore/aft (not sideways; owner crouch rule), torso pitched forward, arms pulled in | Root −0.3 to −0.8; leg pitch ±25–45 (from the [geometry table](14%20Rigid-leg%20reach%20geometry.md)); torso pitch +15 to +30; arms out 10, pitch 30–60 |
| **Stretch** (launch, full extension, contact) | Root raised (on toes: +0.05 to +0.15 is a visual cheat by leaning), legs closer to vertical or one trailing, torso aligned with the travel direction, the striking arm fully extended along the same line | Body line (rear foot → torso → fist) within 15° of straight |
| **Overshoot elasticity** | One stretch beyond the target pose, then a return | 1 overshoot key 2–4 f after the extreme, 5–10% beyond, returning over 6–10 f |
| **Camera assist** (cinematic only) | FOV punch: widen 5–10° over 2 f at release, back over 8 f | Never in gameplay, where the player owns the camera |

**Line of action:** the strongest R6 stretch is when the rear leg, torso and striking arm line up into one straight line toward the target. Contact poses that achieve this read as "stretched" even without scale. The strongest squash is a compact silhouette, with every limb close to the torso and the root low.

**Timing contrast:** a squash held 4–10 f followed by a 2–4 f transition into the stretch gives the "elastic" feel. A slow transition between them reads as a pose change, not elasticity.

**Elasticity in the follow-through:** after contact, let the stretched line *continue* 1–3 frames (the torso goes 3–5° further, the arm 5–8° further) before recoiling into the next squash ([successive breaking](11%20Successive%20breaking%20across%20five%20joints.md)).

## Failure checklist

- [ ] Any part rescaled or stretched (violates the R6 body rule).
- [ ] Squash by leg roll (the splits, per the owner crouch rule).
- [ ] Squash and stretch poses with similar silhouettes (no contrast).
- [ ] A slow squash-to-stretch transition (no snap).
- [ ] Bouncy multi-oscillation "elasticity" (reads as twitch).
- [ ] FOV punch in gameplay.

## Sources and what was read

- [Guilty Gear Xrd talk summary](https://videohighlight.com/v/yhGjCzxJV3E): third-party summary covering scale keying and per-keyframe deformation (31:06, 31:40).
- [Roblox Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D.md): Transform is a CFrame.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (haymaker elasticity request, blocky R6 body for every hero), [Owner crouch rule](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).

## Evidence limits and next exercise

The values are proposals. **Exercise:** pose the squash and stretch extremes of the haymaker. Render silhouettes (flat black) from the side and measure the bounding-box height and length ratio of each. Target at least 1.3× contrast in the main dimension between squash and stretch.

Related: [Index](INDEX.md) · [Rigid-leg geometry](14%20Rigid-leg%20reach%20geometry.md) · [Heavy haymaker ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md) · [Aerial slam ledger](L4%20Pose%20ledger%20-%20aerial%20slam.md) · [Successive breaking](11%20Successive%20breaking%20across%20five%20joints.md)
