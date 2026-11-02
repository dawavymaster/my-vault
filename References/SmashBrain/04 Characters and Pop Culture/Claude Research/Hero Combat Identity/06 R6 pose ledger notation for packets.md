---
title: R6 pose ledger notation used in the hero packets
tags: [research, animation, r6, notation, hero-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# R6 pose ledger notation used in the hero packets

**Purpose:** each hero packet lists 4–6 signature poses. Written as raw CFrame angles they'd be error-prone (axis signs differ between joints). This note defines a **plain-language** notation that an animator converts using track A's [joint map](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/01%20R6%20joint%20map%20and%20rotation%20axes.md).

## The six R6 joints
RootJoint (whole torso relative to the root), Neck, Right Shoulder, Left Shoulder, Right Hip, Left Hip. Limbs are rigid: no elbows, knees or wrists. Every bend has to come from these six joints plus root height and position.

## Notation

| Field | Meaning | Range used |
|---|---|---|
| **Root** | Height offset of the torso in studs (negative = crouch) and travel (fwd/back studs) | −0.6 to +0.4 height |
| **Torso** | Yaw toward or away from the target (TT = toward target, AT = away), lean forward or back, side tilt | yaw ±60°, lean ±30° |
| **Head** | Where the gaze points (target, ground, sky, own hand) and tilt | — |
| **R arm / L arm** | Raise angle from hanging (0° down, 90° forward horizontal, 180° straight up), plus direction (fwd, side, back, across) | 0–180° |
| **R leg / L leg** | Forward swing (+) or back swing (−) from vertical, plus out to the side | −40° to +100° |
| **Support** | Which foot carries weight (R, L, both, none = airborne) | — |
| **Prop** | Where the held object points | — |
| **Hold** | How many 60 fps frames the pose is held | — |

Example: `Root −0.3 / Torso yaw TT 35°, lean fwd 15° / Head on target / R arm 95° fwd / L arm 60° across chest / R leg −20° / L leg +25° / Support L / Hold 3f`.

## Silhouette check
Every signature pose must pass the **thumbnail test**: blacked out against the sky at 30 studs from the gameplay camera, the hero is identifiable by the pose and props alone. Signature poses should therefore use asymmetric arms, a clear torso direction and the hero's prop off the body line.

## Contact and support ledger
Each pose ledger also states the contact (what touches the target or ground) and support (which foot). This is required by the project's R6 directive and track A's [support rules](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/13%20Weight%20shift%20over%20the%20support%20foot.md). A pose without a support foot that isn't airborne will read as floating.

## Failure checklist
- [ ] A pose asks for an elbow or knee bend (R6 can't do it).
- [ ] Two consecutive poses differ in only one joint by under 10° (invisible change, wasted key).
- [ ] No support foot is named for a grounded pose.
- [ ] The pose reads only from the front; the gameplay camera is behind and above.
- [ ] Angles are written as raw axis values without saying which axis convention.

## Sources and what was read
- Vault: [R6 joint map (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/01%20R6%20joint%20map%20and%20rotation%20axes.md), [Readability from the gameplay camera (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/27%20Readability%20from%20the%20gameplay%20camera.md), [R6 production directive](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md).
- No external source.

## Evidence limits and next exercise
The notation is a writing convention, not tested in Eclipse. **Exercise:** have an animator (or Claude in Eclipse) key one packet pose from this notation and screenshot it from the gameplay camera; record any field that was ambiguous.

Related: [Track index](INDEX.md) · [04 M1 families](04%20M1%20string%20families.md) · [91 Hero kit prompt](91%20Claude%20prompt%20for%20writing%20a%20hero%20kit.md)
