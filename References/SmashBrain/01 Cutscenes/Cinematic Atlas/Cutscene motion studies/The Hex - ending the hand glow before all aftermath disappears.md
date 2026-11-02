---
title: "The Hex - ending the hand glow before all aftermath disappears"
tags: [research, cutscenes, motion-study]
date: 2026-10-16
evidence: dense-sampled-frames
implementation_tested: false
---

# The Hex - ending the hand glow before all aftermath disappears

Related: [Cutscene motion studies index](INDEX.md)

## Observed interval and original production study

At 65.375 and 65.500 seconds, the fist retains a strong green outline while pale bursts and particles surround the background figures. At 65.625, the hand is much less luminous even though numerous pale particles remain. At 65.750, the dark hand silhouette still occupies the foreground. At 65.875 and 66.000, its orientation changes and most large surrounding figures have moved toward or beyond the image edges, leaving a quieter background. The 66.125 sample is a facial close-up in a warmer composition; by 66.500 the eyes are visible in that new framing. These observations describe sampled states and a framing discontinuity, not a verified continuous exit animation.

The different decay times prevent the entire event from switching off as one unit. The hand can stop being the brightest object while aftermath still confirms that a larger event occurred. The quieter view before the facial close-up also reduces the amount of competing information carried into the new composition. It would be inaccurate to call the interval a measured recovery to gameplay: this is an animated film passage, and no interactive camera handoff is present in the inspected material.

An original SMASH prototype can use a similar separation of responsibilities. Give the primary hand contour a deliberate end, let restrained world-local residue finish independently, then choose a recovery view that shows the actor's usable orientation. A longer residue should never imply that an expired hazard remains active. Keep gameplay indicators authoritative and clearly distinct from decorative aftermath. The exact order and length are design decisions to test rather than source timings to reproduce.

Run the prototype with three cleanup modes: all layers ending together, the hand ending first and the residue ending first. Review which version preserves ownership without leaving a misleading active-effect appearance. Also interrupt the sequence during each phase and confirm that the fallback does not revive an old hand glow. Deliver a decay chart and an interruption capture when implementation is authorized. The sampled source demonstrates asynchronous visible disappearance, but it cannot certify lifecycle cleanup, memory release or restored controls. Preserve approved locomotion and UI, and do not use a forced non-G idle pose to hide the transition while decorative layers finish.

## Evidence and limits

Source: [Warframe | "The Hex" – Warframe: 1999 Animated Prologue](https://www.youtube.com/watch?v=6McCtGP5wiY); saved publisher channel: PlayWarframe.

Twenty sampled positions were inspected for this interval. No continuous video playback or audio review occurred. The body distinguishes visible observations, uncertainty and proposed tests; none of those production tests was executed. Requested seek positions are not audited source-frame presentation timestamps.

Focus samples: [65.37500s](Evidence/palm/frame-001569-65.37500s.jpg), [65.50000s](Evidence/palm/frame-001572-65.50000s.jpg), [65.62500s](Evidence/palm/frame-001575-65.62500s.jpg), [65.75000s](Evidence/palm/frame-001578-65.75000s.jpg), [65.87500s](Evidence/palm/frame-001581-65.87500s.jpg), [66.00000s](Evidence/palm/frame-001584-66.00000s.jpg), [66.12500s](Evidence/palm/frame-001587-66.12500s.jpg), [66.50000s](Evidence/palm/frame-001596-66.50000s.jpg).

Contact sheets: [Sheet 1](Evidence/palm/sheet-1.jpg) · [Sheet 2](Evidence/palm/sheet-2.jpg).

## Connected motion questions

- [The Hex - distributing a response without losing the foreground gesture](The%20Hex%20-%20distributing%20a%20response%20without%20losing%20the%20foreground%20gesture.md) — identifies the distributed aftermath that remains after the hand dims.
- [The Call - aligning the recovered body with the flight envelope](The%20Call%20-%20aligning%20the%20recovered%20body%20with%20the%20flight%20envelope.md) — compares an ending transition with a sequence whose exit is still outside the evidence.
