---
title: "Few-pose procedural thinking from Overgrowth"
tags: [research, animation, locomotion, procedural, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Few-pose procedural thinking from Overgrowth

**Purpose:** Wolfire's Overgrowth showed that fluid, responsive character motion can come from very few strong poses plus good interpolation and simple procedural rules. That suits R6, which has few joints and is driven by code. This note extracts the transferable idea for *cutscene and stylised overlay* work. It does not replace the BZ1 locomotion, which the owner has fixed.

## Mechanism (own words)

David Rosen's GDC 2014 Animation Bootcamp talk, "An Indie Approach to Procedural Animation", is described by GDC Vault as using simple procedural techniques for interactive, fluid animation from **very few keyframes** (Overgrowth, Receiver, Black Shades). Community summaries report:
- About **13 keyframes total** for the character, with bone transforms interpolated using **spring-like** rather than linear interpolation (Unity and jMonkeyEngine forum posts, secondhand).
- A Texas A&M student reimplementation uses **four keys each for walk and run** (pass and reach, per side), one crouch key and one idle key, with almost everything interpolated. Every state change rebuilds the interpolation from the *current* pose, so transitions can start anywhere.
- Rosen's stated philosophy (Game Developer summary) is that code should take over repetitive animation work so animators spend effort on the poses that matter.
- Polycount discussion notes that keyed poses preserve personality while the rest is procedural.

## R6 translation

1. **A pose library per hero.** For each stylised hero, author 6–10 *strong* poses: guard, ready, taunt peak, hit-recoil, fall, rise, victory, and the psychological-gesture pose (see [psychological gesture](04%20Psychological%20gesture%20and%20character%20rhythm.md)). Cutscene blocking starts by placing these poses and editing them. It does not start from a blank rig.
2. **Transition from the current pose.** In cutscenes, any interrupt (a hit landing mid-gesture) should blend from wherever the body *is* to the reaction pose. Avoid snapping to a canned start. Roblox's `Play(fadeTime)` and `Stop(fadeTime)` crossfade from the current pose; choose fades of 0.05–0.15 s for hits and 0.2–0.35 s for calm changes.
3. **Spring-like settle as an authoring pattern.** Instead of linear in-betweens, arrive with a single overshoot of 5–12% and settle over 4–8 frames. One overshoot only (see [overlap](11%20Overlap%20and%20successive%20breaking%20with%20rigid%20limbs.md)).
4. **What not to transfer:** do not replace the owner-approved BZ1 locomotion with a 4-pose procedural walk. The 322 notes require the pack's exact 40 keys with nothing layered while running. Procedural thinking applies to *new* cutscene acting, stylised upper-body overlays outside running, and future prototypes, and only when authorised.

## Failure checklist

- [ ] Does each cutscene hero have a pose library, rather than poses reinvented per shot?
- [ ] Do interrupts blend from the current pose (no snap to a start pose)?
- [ ] Do settles use one overshoot at most?
- [ ] Is any proposal touching gameplay locomotion? Stop; it is outside scope without owner approval.

## Sources and what was read

- Game Developer summary of the talk: https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation. Fetched (summary-level).
- Texas A&M student reimplementation: https://people.engr.tamu.edu/sueda/courses/CSC474/2016W/demos/ismithgr/index.html. Fetched (4-key walk/run, transitions from the current pose).
- Unity forum thread (13-key claim, community): https://discussions.unity.com/t/an-indie-approach-to-procedural-animation-gdc-video-talk/538228. Search summary.
- jMonkeyEngine thread (spring interpolation, community): https://hub.jmonkeyengine.org/t/dynamic-procedural-character-animation-system/29460. Search summary.
- Roblox AnimationTrack (fade defaults): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Fetched.

## Evidence limits

The GDC video was not watched. The 13-key and spring-interpolation claims are community reports. The R6 adaptation is a proposal. No locomotion change is authorised by this note.

## Next exercise

Build a pose library (8 poses) for one hero in a scratch file. Block a 10-second cutscene beat using only library poses plus breakdowns, and record how much faster blocking went and whether the character read more consistently.

Related: [Track B index](INDEX.md) · [Walk and run personality on BZ1](19%20Walk%20and%20run%20personality%20on%20the%20BZ1%20base.md) · [Movement pack 322](../../Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) · [Retiming an action without moving its meaning](../../Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)
