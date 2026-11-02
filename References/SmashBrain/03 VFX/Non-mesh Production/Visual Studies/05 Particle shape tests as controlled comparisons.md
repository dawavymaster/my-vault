---
title: Particle shape tests as controlled comparisons
tags: [research, vfx, non-mesh, visual-study, particle]
date: 2026-10-16
---

# Particle shape tests as controlled comparisons

Source: [Dogmath — every roblox emitter property in less than 4 minutes](https://www.youtube.com/watch?v=AdgzWAh_yw8). [Local video](../References/Media/AdgzWAh_yw8/reference.mp4) · [sample sheet](../References/Frames/AdgzWAh_yw8/overview.jpg) · [190-second UI frame](../References/Frames/AdgzWAh_yw8/0190.000.jpg).

## Evidence and bounded observations

Sixteen requested times from 0 to 230 seconds were inspected, plus the existing 190-second sample at native size. Intro and black frames are included in that count. This is selected visual inspection, not a review of every property or the narration.

Samples show a white upward column, elongated pale sprites, sparse and dense arrangements, and broader distributions. The 190-second frame shows a ring of small white images over a visible support. Explorer selects ParticleEmitter. The Properties panel visibly displays a Disc shape, outward behavior, ShapePartial at 0 and a zero speed value. The frame establishes a documented type of editor construction, but its high displayed Rate is not adopted as a production budget. The native class is visible here; the entire video has not been certified property by property.

## A disciplined way to learn from the demonstration

Use the video to formulate controlled experiments, then verify meaning against [current ParticleEmitter documentation](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter). A tutorial that moves quickly through properties is useful for finding possibilities, but it can encourage copying a striking state without understanding what remains alive from the previous state. A test should reset or clearly label the particle population before interpreting a changed setting.

For each experiment, lock the texture, background, camera, source transform and duration. Change one class of control at a time: birth distribution, initial velocity, particle-age appearance, or carrier behavior. These classes answer different questions. A ring-shaped birth arrangement says where particles begin; a radial velocity says where they subsequently travel. Confusing the two produces expanding discs when the desired result was a stationary circumference, or static rings when the desired result was an explosion.

An original ring study for SMASH can compare three hypotheses: births around a thin circumference; a few deliberate attachment positions; and an authored ring graphic. Each has a different cost and failure pattern. A swarm of tiny puffs can create attractive irregularity but also visible beads and overlapping brightness. Explicit emitters offer control at the cost of orchestration. A single graphic is inexpensive in object count but can reveal its plane. Choose through the required camera angles rather than through a rule that one representation is always professional.

## Why numbers need context

Do not turn the tutorial's displayed rate into a team default. Particle population depends on birth rate and lifetime, while screen cost also depends on projected size and overlap. A dense tiny ring in a test box and a large aura filling a phone screen are different workloads even if the emitter settings share a number. The meaningful review captures actual device conditions and the effect's visible contribution.

A reduced tier could preserve the ring's outer silhouette using fewer, less overlapping elements, but verify continuity instead of assuming a lower count is equivalent. If the ring becomes a dotted bracelet, change the representation or texture design. Raising rate again may merely undo the budget improvement. If the ring is decorative, it can be omitted before removing an essential attack telegraph.

## Claude exercise and evidence receipt

Choose one visible behavior from the sampled tutorial and state the observation in one sentence. List which settings are visible and which are unknown. Propose a current-engine test with two variants, predicting one likely failure for each. Keep the effect detached from live gameplay until authorized. Record the initial reset state, the changed variable and the camera conditions. Include a normal-speed clip in a later implementation review because a smooth still distribution can still pulse or flicker during motion.

Return a reference receipt that names the exact frame used, not a claim to have watched the whole tutorial. Explain how the test informs the intended hero effect, how it respects the G-only rule, and what evidence would make you abandon the chosen representation. This converts a property tour into a repeatable design lesson.

Related: [Birth and carrier motion](../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) · [Quality tiers](../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) · [Atlas index](../INDEX.md)
