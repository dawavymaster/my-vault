---
title: Successive breaking and overlap across five R6 joints
tags: [research, animation, r6, overlap, follow-through, fluidity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Successive breaking and overlap across five R6 joints

**Purpose:** answer the owner's 2026-10-25 haymaker demand for "successive breaking/overlap" and "that groove, that same twist" using the only five joints R6 has.

## Mechanism

In articulated animation, **successive breaking of joints** means force travels through the body in sequence: hips → spine → shoulder → elbow → wrist. Each joint starts and stops slightly after the previous one, so the end of the chain whips. **Overlap** is the same idea after the stop: parts that started late also finish late and settle after the main mass. If every joint hits its key on the same frame, the body moves like a single statue. The vault's coil note calls this a "spinning statue".

Game animation adds a constraint. Cooper's fundamentals (gameanim.com) place **Inertia & Momentum** under Feel and **Settling** under Fluidity, so follow-through must happen without delaying the gameplay contact.

## R6 translation: the five-link chain

R6's chain from the ground up:

1. **Root** (HRP translation; the Humanoid owns it in gameplay).
2. **RootJoint** (torso orientation and offset; the legs ride on it).
3. **Hips** (legs relative to the torso).
4. **Shoulders** (arms relative to the torso).
5. **Neck** (head relative to the torso).

There is no elbow or wrist, so the **arm is the whip tip**. Its delay relative to the torso is the only "elbow snap" available.

**Offsets for a power strike (60 fps), with contact at frame C:**

| Link | Starts moving toward the strike | Reaches its strike extreme | Settles |
|---|---|---|---|
| Root shift (weight transfer) | C−8 | C−2 | C+6 |
| Hips (rear leg drives, front leg braces) | C−7 | C−1 | C+8 |
| Torso yaw (RootJoint) | C−6 | C (peak speed at C−2) | C+10 |
| Striking shoulder | C−4 | C | C+12 (overshoot key at C+3) |
| Off-arm shoulder (pulls back) | C−5 | C | C+10 |
| Head | C−6 (eyes lead: turns to the target first) | C−2 (stabilised) | holds |

Rules of thumb:

- **Start order:** proximal before distal (root/torso before arm), 1–3 frames apart. Exception: the head and gaze can lead everything by 2–6 frames as intent.
- **Stop order:** proximal also stops first. The torso decelerates while the arm is still travelling. That deceleration is what makes the arm look thrown.
- **Settle order:** distal settles last. The arm overshoots 5–10° past its contact angle at C+2…C+4 and returns over 6–10 frames. The torso overshoots 3–5°.
- **Magnitude decays down the chain in the settle.** Root ±0.03 studs, torso ±3°, arm ±8°, head ±2° (the head stays stable on target).

## Overlap on rigid R6 without noise

R6 has no flesh or cloth on the default body, so overlap must be authored as **timing offsets of whole parts**, not oscillations. One overshoot and return per joint per action is enough. Several oscillations on a rigid block read as vibration, which is the owner's "twitchy" complaint. Costume accessories (capes, hair) can carry secondary motion separately, with their own settling deadline (see the vault note on secondary motion with a settling deadline).

## Failure checklist

- [ ] All five joints key on the same frame (statue).
- [ ] The arm starts before the torso in a power strike (arm-only punch, the "windmill arms" failure).
- [ ] The torso keeps accelerating through contact while the arm stops (the arm lags and the hit looks soft).
- [ ] More than one overshoot per joint (vibration).
- [ ] The head swings with the torso instead of holding the target.
- [ ] Offsets so large the strike's contact frame moves (gameplay timing broken).

## Sources and what was read

- [gameanim.com, five fundamentals](https://www.gameanim.com/?p=52801): read the sub-concept names Inertia & Momentum, Settling, and Blending & Transitions.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (haymaker request, 2026-10-25), [Coil note](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md), [Compact punch study](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/03%20Compact%20punch%20-%20whole-body%20motion%20without%20windmill%20arms.md).
- The successive-breaking principle is standard animation pedagogy. No external page was quoted for it here.

## Evidence limits and next exercise

The offset table is an original proposal, not measured from reference footage in this pass. **Exercise:** author the same haymaker twice with identical extremes, once with every joint keyed on frame C and once with the offsets above. Review side by side at normal speed. Then measure per-joint peak-speed frames from the keyframe data to confirm the order root → torso → arm.

Related: [Index](INDEX.md) · [Hip-shoulder separation](12%20Faking%20hip-shoulder%20separation.md) · [Heavy haymaker ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md) · [Easing and spacing](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md) · [Secondary motion with an explicit settling deadline](../../Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)
