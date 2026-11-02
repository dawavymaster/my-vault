---
title: "Overlap and successive breaking with rigid limbs"
tags: [research, animation, overlap, follow-through, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Overlap and successive breaking with rigid limbs

**Purpose:** the owner asked for Haymaker "successive breaking/overlap, hip-shoulder coil and explosive unwind" (2026-10-25). R6 has only six rigid parts, so overlap must come from **offsetting when each part moves**. Bending is not available.

## Mechanism (own words)

**Follow-through and overlapping action** (Thomas and Johnston): different parts move at different rates and loose parts keep going after the body stops. **Drag** is a part lagging behind the part that leads it. Richard Williams's *Animator's Survival Kit* devotes a chapter to overlapping action and weight, and animators commonly teach **successive breaking of joints**: in a whip-like action, motion travels through the chain one joint after another (hips → chest → shoulder → elbow → wrist), each joint peaking slightly after the previous one.

On a flexible rig this produces a curve. On a rigid rig it produces a **timing cascade**: the same idea expressed purely through start, peak and settle times.

## R6 translation: the cascade table

R6 chain: **HRP/root → torso (RootJoint) → shoulder → (arm end)**, plus the side branches **torso → head** and **torso → hips**. Offsets are at 30 fps.

| Action | Lead | +1–2 frames | +2–4 frames | +3–6 frames (settle) |
|---|---|---|---|---|
| Haymaker / cross | Root yaw and weight shift toward the target | Torso yaw unwinds | Shoulder pitch and yaw drive the arm to contact | Head settles. The rear arm swings back as a counter (opposite direction) |
| Stopping from a run | Root decelerates (feet plant) | Torso pitches forward 6–12° past vertical | Arms swing forward 20–35° past rest | Torso returns, arms return, head last |
| Sudden turn to look | Head | Torso (50–80% of the head angle) | Root and feet step | Arms swing out slightly from the turn's centrifugal "drag", 5–10° |
| Landing | Feet contact, root drops | Torso pitches forward | Arms drop and lag (continue down 10–20° after the torso stops) | Head nods 4–8°, then everything rises |

**Overshoot on settle:** let the last part in the chain pass its rest value by 5–15% of its travel, then return over 4–8 frames. Use one overshoot only. Two or more oscillations is a spring, and it reads as rubbery or twitchy on rigid blocks.

**Coil and unwind (hip-shoulder separation):** R6 has no separate hip and chest, so "separation" is expressed between the **legs and root** (lower) and the **torso** (upper).
- Coil: the torso yaws 25–40° away from the target while the feet stay planted. Stage this as a pivot if it exceeds about 15° (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)).
- Unwind: the root and legs start rotating toward the target 1–2 frames *before* the torso does. The torso then whips past them and ends 10–20° beyond the facing direction at contact.
- The delay between lower and upper body peaks is the "groove" the owner described. On R6 it is the whole effect.

**Secondary objects (capes, hair accessories, held props):** follow the same cascade with an extra 2–4 frames of lag. Capes are physical costume meshes, so animate them or use constraints. Never replace them with VFX.

## Failure checklist

- [ ] Do the root, torso, shoulder and head peak on different frames, 1–4 frames apart?
- [ ] At most one overshoot per settle?
- [ ] In a strike, does the lower body lead the upper body?
- [ ] Do the counter-arms move opposite to the striking arm?
- [ ] Do parts *arrive* together and dead-stop? That is the robotic look; stagger the arrivals.
- [ ] Did the cascade cause foot sliding? Re-check the planted feet after any root or torso change.

## Sources and what was read

- Wikipedia summary of the twelve principles (follow-through, overlapping action, drag, arcs, secondary action): https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation. Fetched.
- AWN review of *The Animator's Survival Kit*: https://www.awn.com/print/animationworld/animators-survival-kit-most-valuable-how-animate-book-you-will-ever-want-own. Search summary only (chapter structure).
- Faber, *Animator's Survival Kit: Walks* mini-guide page: https://www.faber.co.uk/product/9780571358410-the-animators-survival-kit-walks/. Listing only.
- The owner's Haymaker feedback (2026-10-25) in [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits

Williams's text was not read. "Successive breaking" is described from general animation teaching. The cascade offsets are proposals that need testing on the Haymaker rebuild with normal-speed review.

## Next exercise

Take the Haymaker reference clip named in the vault. Mark, frame by frame, when the hips, chest, shoulder and fist of the reference peak. Convert those offsets into the R6 cascade, author the move, and compare the reference and candidate timing side by side.

Related: [Track B index](INDEX.md) · [Twelve principles audited](12%20The%20twelve%20principles%20audited%20for%20rigid%20R6.md) · [R6 coil unwind and a legible spin axis](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md) · [Secondary motion with an explicit settling deadline](../../Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)
