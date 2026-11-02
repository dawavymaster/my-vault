---
title: "Silhouette and line of action with rigid blocks"
tags: [research, animation, posing, silhouette, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Silhouette and line of action with rigid blocks

**Purpose:** give Claude a mechanical way to build and check a strong pose on a rig that cannot curve.

## Mechanism (own words)

The University of Washington animation posing assignment states the classic rules:
- The **line of action** is an imaginary curve, usually a C or an S, running through the pose and showing where force goes. Even a standing pose has a slight curve, never a dead-straight line.
- Check the **silhouette** with the character shown as a flat black shape. The pose must read from the shape alone.
- Avoid **twinning**, where the left and right sides mirror each other.
- Build a readable body pose before relying on facial expression.

Animator Island adds the balance check: drop a vertical line from the centre of gravity, and the pose is stable if it lands inside the support area under the feet.

## R6 translation: building a curve out of straight segments

R6 cannot bend a spine. The line of action is approximated by a **chain of angled segments**: support foot → leg → torso → head (or → arm). Each joint angle bends the chain.

**C-curve recipe (power, reach, lunge):**
1. Support leg pitched back 15–25°, so the foot is behind the hips.
2. Torso pitched forward 10–20° (the same direction of travel).
3. Head pitched *up* 5–10° relative to the torso, so it keeps looking at the target. This closes the C.
4. The leading arm continues the line forward, and the rear arm extends back or down as a counterweight.

**S-curve recipe (relaxed confidence, contrapposto):**
1. Weight on one leg; root shifted 0.2–0.3 studs over that foot.
2. Torso roll of 3–6° away from the weight side (see [weight shifts](09%20Weight%20shifts%20and%20contrapposto%20on%20R6.md)).
3. Head roll of 3–5° *back* toward the weight side, which completes the S.

**Straight line (deliberate):** use it only for rigid authority (a soldier at attention, a robot) or for the instant of maximum extension in a strike, where the line from foot to fist *should* be straight.

## Silhouette test procedure for Claude

1. Pick the actual shot camera, not a free view.
2. Make every character part one flat colour against a flat background. In a test place this can be a dark material with lighting removed, or a render pass.
3. Check four things: (a) Can the action be named? (b) Is at least one arm separated from the torso shape, with **negative space** between them? (c) Are the two characters' silhouettes separate, or merged into one blob? (d) Do the arms avoid crossing the head?
4. If the arms overlap the torso in silhouette, rotate the *body* 20–40° toward 3/4 relative to the camera before changing the pose itself. On R6, a 3/4 view almost always reads better than flat front or flat profile.

## Twinning rules for R6

- Never give both arms the same pitch and abduction in a held pose. Offset them by at least 15° in one axis.
- Never give both legs the same pitch, except in a deliberate soldier stance or a jump tuck.
- Offset the timing between the left and right sides by 2–4 frames (see [overlap](11%20Overlap%20and%20successive%20breaking%20with%20rigid%20limbs.md)).

## Failure checklist

- [ ] Is the line of action nameable (C, S or deliberate straight)?
- [ ] Does the CoG plumb line land inside the support area, or is the pose deliberately falling?
- [ ] Is there negative space between at least one arm and the torso?
- [ ] Is twinning absent (≥15° offset)?
- [ ] Is the camera at 3/4 rather than flat front, unless that is deliberate?
- [ ] Do the two characters' silhouettes stay separate at the key frame?

## Sources and what was read

- University of Washington CSE 458 posing project: https://courses.cs.washington.edu/courses/cse458/20au/content/projects/project6_animation_a/index.html. Fetched: line of action, silhouette, twinning, weight.
- Animator Island, "Principles of Animation Physics: Part 4" (centre of gravity): https://www.animatorisland.com/principles-of-animation-physics-part-4/. Fetched.
- Animation Mentor, Anthony Wong's appealing-poses tutorial (2026): https://www.animationmentor.com/blog/tutorial-building-appealing-character-poses-for-animation/. Already cited by vault note 06 (directed production). Only the search summary was re-read here.

## Evidence limits

The recipes are original R6 adaptations and have not been tested on a SMASH rig in this session. The silhouette procedure assumes a test place, never the live game.

## Next exercise

Take three key frames from an existing approved cutscene. Run the silhouette procedure and log the failures. Repose one failure using only body rotation relative to the camera, and compare.

Related: [Track B index](INDEX.md) · [Weight shifts](09%20Weight%20shifts%20and%20contrapposto%20on%20R6.md) · [Channel budget](07%20The%20R6%20expressive%20channel%20budget.md) · [Translate flexible poses into rigid R6](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/29%20Translate%20flexible%20reference%20poses%20into%20rigid%20R6.md)
