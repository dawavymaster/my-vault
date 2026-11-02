---
title: "Animatics and greybox previs in Studio"
tags: [research, animatic, previs, planning, claude-campaign, track-j]
date: 2026-10-25
---

# Animatics and greybox previs in Studio

**Purpose:** define a cheap animatic step for SMASH cutscenes (boards or greybox clips timed to sound) that catches pacing problems before expensive animation and VFX work.

## Mechanism (own words)

An animatic is a storyboard played in time, usually with sound. StudioBinder's guide makes three points:
- **Sound is what turns boards into an animatic.** Music is the easiest and most important addition (timing and emotion). Dialogue adds more, and sound effects help least but still flesh it out.
- **Detail level is a trade-off.** Enough to get the point across, not months of work. Keyframes (start and end poses of a motion) are enough to suggest movement.
- **Let sound carry missing motion.** If a keyframe pair doesn't communicate an action, a sound effect often does.

Atomhawk, an outside art studio, describes making sketches that became animatics for Injustice 2's cinematic endings, setting timing and camera movement before final work (search-result summary of their project page, a lead).

## The SMASH animatic ladder
1. **Text timing pass (5 minutes):** the shot list (note 43) read aloud with a stopwatch against the chosen music. Catch impossible density, such as 4 actions in 1 s.
2. **Board animatic (30 minutes):** greybox stills (note 42) placed on the timeline at shot durations, with music and temp SFX, exported as video.
3. **Greybox motion previs (2 to 4 hours):** R6 dummies with blocked key poses (stepped keys, no polish), the real camera tracks, coloured VFX volume blocks, and the real music. Play it in Studio and capture.
4. **Review** (note 46). Lock timing. Only then animate in Eclipse and author VFX in Forge.

The owner has complained about things that "happen too fast and are hard to grasp" and about twitchy, improper footwork. Steps 1 to 3 catch the pacing half of that before animation; the animation half is diagnosed in Tracks A and B.

## Application to Smash Universe
- Keep the animatic **as the timing contract**: final animation and VFX must hit the same contact times (the one-timing-contract note in Studio Mastery).
- Use the existing authored clock (UltimateConfig101 maps an authored 18 s clock to real seconds). For 40-second cutscenes, author directly in real seconds or confirm the mapping first.
- Save each animatic export in the hero's vault folder as evidence.

## Failure checklist
- [ ] Skipping straight to final animation (pacing problems found late).
- [ ] An animatic without sound (timing judged in silence).
- [ ] Final animation drifting from animatic contact times.
- [ ] Polishing greybox poses (wasted effort; it's disposable).

## Sources (what was read)
- StudioBinder "How to make an animatic" (sound priorities, detail balance, keyframes, let sound carry): https://www.studiobinder.com/blog/how-to-make-an-animatic/ (secondary).
- Atomhawk Injustice 2 project page (sketches, then animatics for timing and camera; via a search summary): https://atomhawk.com/project/injustice-2/ (lead).
- Vault: [One timing contract across Eclipse, Blender and Forge](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md).

## Evidence limits
Time estimates per step are guesses. The Atomhawk claim comes from a search summary and the page wasn't read directly.

## Next exercise
Run step 1 (text timing pass) on the three example shot lists (notes 61 to 63) and record any shot whose actions can't fit its duration.

Related: [Storyboard rules](42%20Storyboard%20rules%20for%20R6%20cutscenes.md) · [Animatic review questions](46%20Animatic%20review%20questions.md) · [Block stepped then spline](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/17%20Block%20stepped%20then%20spline%20without%20losing%20poses.md) · [INDEX](INDEX.md)
