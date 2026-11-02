---
title: "Jumps and landings as locomotion punctuation"
tags: [research, animation, locomotion, jump, landing, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Jumps and landings as locomotion punctuation

**Purpose:** the owner's latest Haymaker correction (2026-10-25) was that the reference showed a **high jump and spin** into the punch, and the build missed it. Jumps need an honest takeoff, arc and landing on R6. This note gives the physics and timing.

## Mechanism (own words)

- During a jump, the **CoG follows a parabola** regardless of what the limbs do (Animator Island). Spinning or flailing does not change the arc.
- Height and airtime are linked: airtime t = 2·√(2h/g). The arc must be timed to the gravity the scene implies.
- Anticipation scales with height. A higher jump needs a deeper, longer crouch.
- Landing absorbs momentum. Compression depth and duration scale with the fall height. Hold the compression briefly, then recover.

## R6 translation

**Gravity choice.** Roblox default gravity is 196.2 studs/s². Cinematic jumps often feel better "floatier" than literal physics at R6 scale. Pick one gravity per scene and keep it, or the arcs feel inconsistent.

| Jump height (studs) | Airtime at 196.2 | Airtime at a stylised 100 | Anticipation | Landing compression |
|---|---|---|---|---|
| 2 (hop) | 0.29 s | 0.40 s | 3–5 frames, root −0.2 | 3–4 frames, root −0.2 |
| 6 (fighter leap) | 0.49 s | 0.69 s | 6–8 frames, root −0.4 | 5–8 frames, root −0.5 |
| 12 (super leap, Haymaker-type) | 0.70 s | 0.98 s | 8–12 frames, root −0.6, arms back | 8–12 frames, owner tuck crouch, root −0.9 to −1.1 |
| 25+ (heroic) | 1.0 s | 1.41 s | 10–15 frames | Superhero landing (fist or knee down), hold 8–15 frames |

**Key the HRP arc correctly:** ease *out* of takeoff (decelerate going up) and ease *in* to landing (accelerate coming down), with the apex in the middle. A symmetric Cubic InOut on the vertical channel only, plus *linear* horizontal travel, gives a near-parabola. A mid key at the apex is required. Never key a jump as a straight linear up-then-down; that is the classic floaty or robotic error.

**Spin in the air (Haymaker-type):** the spin axis passes through the CoG (the torso centre). Rotate the HRP about its own centre, and do *not* move the root in a circle. Spin speed is about 360° per 0.3–0.5 s at the apex. Tuck the limbs during the spin (arms to the torso, legs pitched toward the torso, per the owner tuck rule) and extend at the strike. Limbs extended = slower read, tucked = faster. This matches angular momentum intuition even though R6 is not simulated.

**Apex hang:** the owner asked for "apex hang". Spend 15–25% of the airtime within the top 10% of the height. A parabola already does this naturally; Cubic InOut on the vertical channel approximates it.

**Landing order:** feet contact → root continues down 0.1–0.2 beyond the contact pose (overshoot), arms drop and lag 2–3 frames, head last → hold 2–6 frames → rise over 8–15 frames, unless landing *into* the next action, in which case the compression becomes that action's anticipation.

## Failure checklist

- [ ] Airtime consistent with height and the scene's gravity.
- [ ] Apex mid key present; vertical eased and horizontal linear.
- [ ] The spin pivots about the torso centre, not around a root offset.
- [ ] The takeoff has a crouch scaled to the height.
- [ ] Feet do not slide on the takeoff plant or the landing plant.
- [ ] The landing compression is held, or flows into the next action. It never snaps to idle.
- [ ] Compared against the actual reference clip (the Haymaker lesson: do not misread a jump as a lunge).

## Sources and what was read

- Animator Island, CoG parabola during a jump: https://www.animatorisland.com/principles-of-animation-physics-part-4/. Fetched.
- Wikipedia twelve principles (anticipation, arcs, timing): https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation. Fetched.
- Roblox default gravity (196.2 studs/s²) is a well-known Workspace.Gravity default; not re-fetched this session.
- Vault: Haymaker feedback, 2026-10-25, in [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits

Airtimes were computed from the formula. The stylised gravity value is a proposal. The Haymaker reference clip was not inspected in this track; whoever rebuilds it must inspect it.

## Next exercise

Plot the HRP height curve of the current Haymaker take against an ideal parabola for its height. Report the maximum deviation and whether an apex key exists. Then compare with the reference clip's jump timing frame by frame.

Related: [Track B index](INDEX.md) · [Flight and hover](23%20Flight%20and%20hover%20poses%20for%20flying%20heroes.md) · [Twelve principles audited](12%20The%20twelve%20principles%20audited%20for%20rigid%20R6.md) · [Foot contacts and landing receivers](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
