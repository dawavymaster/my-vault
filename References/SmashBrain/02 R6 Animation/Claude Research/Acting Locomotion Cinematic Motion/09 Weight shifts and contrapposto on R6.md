---
title: "Weight shifts and contrapposto on R6"
tags: [research, animation, weight, balance, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Weight shifts and contrapposto on R6

**Purpose:** weight shifts are the most common "small" motion in a cutscene (settling, listening, preparing). Claude tends to rotate the torso and forget that the *centre of gravity* must move over a foot. This note gives the R6 procedure.

## Mechanism (own words)

Per Animator Island:
- A body is balanced when its centre of gravity (CoG, roughly the belly in a standing human) sits over the support area of the feet.
- To lift a foot, the CoG must first travel over the other foot.
- A sideways weight shift shows as **contrapposto**: the hip *rises* on the weight-bearing side and the shoulder *drops* on that side. The shoulder line and the hip line tilt in opposite directions, and Animator Island notes this should read even in a waist-up shot.
- During a jump, the CoG follows a parabola no matter what the limbs do.

Order matters. **The CoG moves first, then the free foot lifts.** If the foot lifts before the weight arrives, the character looks like it is floating or about to fall.

## R6 translation

R6 has no separate pelvis. The hip sockets are at the bottom of the torso, so "the hip rises" is expressed by moving the **root** and **rolling the torso**.

**Weight onto the left foot (stance width 1.2 studs):**

| Frame (30 fps) | Root position (relative to rest) | Torso roll | Left hip / right hip | Head |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 / 0 | 0 |
| 4 (ease in) | Small dip: down 0.05 studs | 0 | — | — |
| 10 | X toward the left by 0.3–0.35 studs, down 0.08 | Roll 3–5° so the free (right) side sits lower, matching a human pelvis dropping on the free side | Counter-rotate both legs so the feet stay planted (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)) | Roll back 2–3° to keep the eyes level |
| 14 | Settle: overshoot of 0.03 studs, then back | — | — | — |
| 14+ | The right foot is free to lift or step | — | — | — |

Notes:
- **R6 cannot do true contrapposto.** In a human, the hip line and the shoulder line tilt in opposite directions. On R6 both lines belong to the *same rigid torso block*, so they always tilt together. Choose which line to sell. This note proposes selling the **hip/leg read**: the weight leg stays near vertical under the root, the free leg angles slightly out and forward, and the torso rolls so the free side is lower. Then build the *opposing* line from the **head counter-roll** and from the free-side arm hanging slightly away from the body. Test the opposite choice too (selling a dropped weight-side shoulder) and keep whichever reads better at the shot camera. Confirm roll sign conventions on the actual rig.
- **Feet must not move** while the root travels. Every root translation requires matching leg counter-rotation, or the feet slide. This is the single most common R6 footwork bug.
- The dip before the shift (frame 4) is a tiny anticipation. Weight unloads before it travels.
- Total shift time of 8–14 frames reads as natural. Use 4–6 for a fighter's quick shift and 18–24 for a tired or heavy character.

**In a guard stance:** keep about 60/40 weight on the rear foot when defensive and the reverse when aggressive. Shift the root about 0.15 studs toward the loaded foot. This invisible-seeming bias changes how the stance reads.

## Failure checklist

- [ ] Does the CoG (the root) arrive over the support foot *before* the other foot lifts?
- [ ] Do the feet stay planted during the shift? Measure the foot world position drift. Target under 0.02 studs per frame; the owner kick rule uses under 0.05 studs per frame for a support foot.
- [ ] In a relaxed hold, does an opposing line exist (head counter-roll, arm hang) even though the R6 torso keeps the shoulder and hip lines parallel?
- [ ] Is the head counter-rolled so it does not tilt with the torso unintentionally?
- [ ] Is there no torso-only "shift" where the root does not move?

## Sources and what was read

- Animator Island, centre of gravity and contrapposto: https://www.animatorisland.com/principles-of-animation-physics-part-4/. Fetched.
- AWN, "Animation lesson: centre of gravity (part two)": https://www.awn.com/print/blog/animation-lesson-center-gravity-part-two. Search snippet only: lifting a leg requires shifting weight over the CoG.
- Animation Mentor turnaround tutorial (weight shifts filmed from self-reference): https://www.animationmentor.com/?p=46272. Search summary only.

## Evidence limits

Frame values are original proposals. Roll sign conventions depend on the rig's joint axes and must be confirmed by inspection. No weight-shift reference footage was viewed in this session; use the vault's real-motion footage before authoring.

## Next exercise

Author the left-shift table on a test R6 rig. Log foot world positions per frame and confirm the drift target. Then repeat with root translation only and no leg counter-rotation, to see and record the slide magnitude as a warning example.

Related: [Track B index](INDEX.md) · [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md) · [Silhouette](08%20Silhouette%20and%20line%20of%20action%20with%20rigid%20blocks.md) · [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md) · [Real Motion](../../Motion%20Atlas/Real%20Motion/INDEX.md)
