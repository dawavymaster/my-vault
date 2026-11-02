---
title: "Receiving force as cinematic acting"
tags: [research, animation, acting, hit-reaction, cutscene, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Receiving force as cinematic acting

**Purpose:** Track A covers gameplay hit mechanics. This note covers the **acting** of being hit in a cutscene: how a receiver's body explains the force, the character's toughness, and what changes in them afterwards.

## Mechanism (own words)

- **Action and reaction** (Animator Island's physics series lists action-reaction and momentum among its principles): the receiver moves in the direction of the applied force, proportional to the force and inversely to their mass or resolve.
- A DevForum critique of an R6 shooting animation (community) said the hit reaction was **too quick** to read and suggested holding the torso for a moment before falling. Another said a rig under fire looked "calm" and needed visible tension.
- Acting layer (Hooks): a reaction is also a *thought*. The character registers the hit, evaluates the damage and decides (to retaliate, to fall, to laugh it off). The *decision after the hit* is what defines a character (see [decision beat](02%20Thinking%20before%20moving%20the%20readable%20decision%20beat.md)).
- The vault's Studio Mastery note "The receiver completes the visual explanation of a strike" establishes that the strike only reads if the receiver responds to it. This note adds the acting phases.

## R6 phases of a received heavy blow (30 fps)

| Phase | Duration | Body |
|---|---|---|
| 1. Contact | 0–2 frames | Hit-stop: both bodies hold (2–4 frames total, cutscene presentation only) |
| 2. Drive | 3–8 frames | The **struck part moves first**. A face hit snaps the head 25–45° away. A body hit pitches the torso 20–35° around the impact. Then the root follows in the force direction (0.5–2 studs for a heavy hit). The arms lag 2–3 frames (overlap) and fly away from the force |
| 3. Catch | 4–10 frames | The support foot plants or a step-back catches the weight (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)). If no catch is possible, the character falls |
| 4. Register | 6–15 frames | A held moving pose: the head stays turned, the torso bent. The character "feels it" |
| 5. Decision | 6–20 frames | The head returns *first* toward the attacker (attention). Then a choice: retaliate (fast anticipation), defiant recover (slow rise, chest up), or collapse (root drops with the legs folding per the owner tuck rule, then falls) |

**Toughness as timing:**
- A **tough** character (Superman type) has a short drive (root travel 0.3–0.6), almost no register (4–6 frames) and a fast, defiant head return. The status stays high.
- A **vulnerable** character has a long drive, a long register (12–20 frames) and a hand going to the hit spot (the arm pitched to cover the struck area).
- A **comedic** or trickster character overreacts (a big drive), then a beat of stillness, then an exaggerated recovery.

**Direction must match the strike.** A hook from the left drives the head and torso to the right, with root travel along the fist's exit direction. Reactions in the wrong direction are a common Claude error, because the reaction gets authored separately from the attacker.

## Failure checklist

- [ ] Does the struck part move first, then the root?
- [ ] Is the reaction direction consistent with the strike vector?
- [ ] Is there a catch (a step or plant) or an honest fall? No floating recovery.
- [ ] Is the register beat long enough to read (≥6 frames for a heavy hit)?
- [ ] Does the decision after the hit fit the character's toughness and status?
- [ ] Hit-stop is presentation only, with no gameplay stun change.

## Sources and what was read

- DevForum, "Feedback on animation" (R6 critiques: too-quick reaction, lack of tension, markers for muzzle flash): https://devforum.roblox.com/t/feedback-on-animation/1778632. Fetched. Community leads.
- Animator Island physics series, part 4 (lists action-reaction and momentum principles): https://www.animatorisland.com/principles-of-animation-physics-part-4/. Fetched.
- Hooks masterclass listing (thinking, emotion, action): https://pure.southwales.ac.uk/en/activities/masterclass-ed-hooks-acting-for-animators-part-i-and-part-ii/
- Vault: [The receiver completes the visual explanation of a strike](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/71%20The%20receiver%20completes%20the%20visual%20explanation%20of%20a%20strike.md).

## Evidence limits

The phase durations are original proposals. Real hit-reaction footage was not viewed in this track. Inspect the vault's real-motion and anime reaction references before authoring. Gameplay control rules (G-only knockdown, short M1/parry and X/C/V grab limits) are not affected.

## Next exercise

Author the same face-hit for three characters (tough, vulnerable, comedic) using only timing and amplitude changes. Review them side by side and check that the character difference reads without VFX.

Related: [Track B index](INDEX.md) · [Heavy blow beat sheet](36%20Beat%20sheet%20receiving%20a%20heavy%20blow.md) · [Empathy dose](05%20Empathy%20in%20a%2040-second%20fight%20cutscene.md) · [Recovery should prepare the next intention](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/72%20Recovery%20should%20prepare%20the%20next%20intention%20instead%20of%20snapping%20to%20idle.md)
