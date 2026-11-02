---
title: "Curve Editor conversion and Euler order"
tags: [research, animation, roblox, curve-editor, rotation, track-h, claude-campaign]
date: 2026-10-25
---

# Curve Editor conversion and Euler order

**Purpose:** explain exactly what happens when a clip is opened in Roblox's Curve Editor, so nobody damages an approved SMASH animation by "just looking at the curves".

## Mechanism (official facts, own words)

- Opening the Curve Editor converts a KeyframeSequence into a **CurveAnimation**. Studio shows a confirmation popup.
- The editor has a **Default Rotation Type** setting: Euler Angles (the default) or Quaternions. If it is Euler, existing quaternion rotations are converted to Euler using the chosen Euler order, and the docs state this cannot be converted back. Motion between keys may change, especially near gimbal lock.
- If it is set to Quaternions before converting, the conversion preserves the quaternions and the animation stays the same.
- Interpolation modes in curves: Linear (default), Constant and Cubic. Only Cubic has tangents. Unset tangents follow their opposite tangent; right-click → Set Tangent to Zero flattens one.
- Quaternion curves look odd: each segment is drawn as a 0 → 1 progress curve between two orientations, not as angle values.
- Euler order (XYZ, XZY, YXZ, YZX, ZXY, ZYX): changing it on an existing Euler track changes the motion, because stored values are kept but the composition order changes.
- On conversion, Studio adds keys so bounce and elastic segments survive; later, Generate Curve can recreate them.

## Why it matters for twitch

Euler interpolation of a large or multi-axis rotation does not follow the shortest path. A shoulder going from (80°, 0°, 40°) to (−20°, 30°, −10°) interpolated per axis can swing through a pose neither key contains. On rigid R6 blocks, that unintended mid-pose reads as a wobble or flip. The Eclipse diagnosis note warns about the same class of problem (179° → −179° is a two-degree turn, not a 358° reversal).

## Application to Smash Universe

1. Set Default Rotation Type to **Quaternions** before ever opening the Curve Editor in a SMASH place.
2. Only open **copies** of clips in the Curve Editor (C18 rule).
3. When an Eclipse or Blender export shows a mid-segment flip, compare the Euler and quaternion paths of that segment before adding corrective keys.
4. Spins deliberately over 180° need intermediate keys whatever the rotation type, so the turn direction is unambiguous ([A23](../R6%20Combat%20Animation/23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)).

## Failure checklist

- [ ] Original clip opened in the Curve Editor with Euler default.
- [ ] Euler order changed on an existing track without re-reviewing motion.
- [ ] Large multi-axis rotation keyed with no breakdown key.
- [ ] Tangent edits made without a before/after normal-speed review.

## Sources and what was read

- Roblox Curve Editor: https://create.roblox.com/docs/animation/curve-editor. Read in full.
- Roblox KeyInterpolationMode enum: https://create.roblox.com/docs/reference/engine/enums/KeyInterpolationMode. Read.
- Vault: [Eclipse curves, contacts and twitch diagnosis](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20curves%20contacts%20and%20twitch%20diagnosis.md).

## Evidence limits

No conversion was performed. Whether Eclipse writes KeyframeSequence or CurveAnimation data is not verified here.

## Next exercise

In a disposable place, convert one copy with Euler default and one with Quaternion default, then sample the same joint at 10 evenly spaced times and compare.

Related: [Track H index](INDEX.md) · [Native editor facts](09%20Native%20Animation%20Editor%20facts%20that%20bite.md) · [Easing direction witness](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md)
