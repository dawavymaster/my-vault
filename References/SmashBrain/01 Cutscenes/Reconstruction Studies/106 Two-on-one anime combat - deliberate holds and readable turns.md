---
title: 106 Two-on-one anime combat - deliberate holds and readable turns
date: 2026-10-26
tags: [cutscenes, R6, anime, staging, timing]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 106 Two-on-one anime combat - deliberate holds and readable turns

## What was inspected

[YakNon — Sukuna vs Yuji and Maki, JJK214–215 Roblox Animation](https://www.youtube.com/watch?v=Hq6oIpq0-Ko) was sampled across 0–104 seconds. The title supplies the character identities; this is a fan recreation, not a verified reading of the manga chapters. The visible scene uses block-shaped bodies, distinctive hair, facial markings, a blue-grey city, railings and fractured rectangular scenery. Source rig topology and native-engine rendering were not inspected.

At approximately 4.53 seconds, the pink-haired fighter and tattooed black-haired fighter occupy a tight shared composition. Around 18.1, the higher angle reveals both bodies beside the wall. Around 40.7, thin red accents converge on the pink-haired fighter. Around 63.32, a wider elevated view includes the three participants, making the two-on-one arrangement easier to read than the preceding portraits. Later samples show a green-haired fighter close to the tattooed fighter and large suspended pieces of scenery.

Thirty consecutive decoded images at 85.5–85.983333 seconds were inspected. Early images show the tattooed fighter turning with the green-haired fighter partly behind him. Several adjacent images repeat nearly identical poses. The framing then presents the tattooed fighter more frontally; the opponent occupies the left foreground again near the end. This short strip demonstrates pose grouping and a changing view. It does not establish the creator's authoring frame rate, the complete contact mechanism, or whether each repeated image comes from intentional holds versus export cadence. See [decoded evidence](../Records/dense029.json).

## Original R6 direction exercise

Build a three-person exchange around one tactical question: which attacker currently owns the defender's attention? Give the secondary attacker a visible preparation beat, a route, and a readable arrival. Avoid having both attackers begin identical punches simultaneously from opposite sides merely to fill the screen. A failed attack can create the opening for the second attacker. That cause-and-effect relationship is more informative than three independent motion loops.

Start with three silhouette keys and a fixed witness camera. Mark each participant's root, facing and support state. Make the defender's first turn reveal a commitment, then give the second attacker a different approach vector. In a rigid R6 rig, communicate a guard through whole-arm orientation, torso opposition and root yaw. Do not recreate the source's close composition by adding elbow joints or hiding impossible body intersections behind hair.

Use a held pose to let the audience read a decision, not to make the character inert. A held threat can retain a strong line of action while the camera changes the audience's information. Conversely, repeated one-frame direction reversals are not useful exaggeration. Compare the character in world space before blaming the camera: a nearly constant world-space pose can look active during an orbit, while a noisy root can look deceptively calm under a tracking camera.

Apply all twelve principles using the evaluation table in [95 R6 anticipation - responsive input and all twelve principles](95%20R6%20anticipation%20-%20responsive%20input%20and%20all%20twelve%20principles.md). For this exercise, emphasize anticipation, staging, arcs, timing, follow-through and exaggeration. Translate squash and stretch into compressed and extended silhouettes without deforming the six body parts. Secondary motion should support the tactical beat; add neither random shaking nor unauthorized Flash afterimages. Preserve approved locomotion when the scene returns control.

## Review contract and compact prompt

Show three outputs: body-only fixed view, body-only directed edit, and the final edit with restrained effects. The reviewer must identify the active attacker, defender's facing and remaining escape route at each contact. Stop and repair any exchange whose meaning depends entirely on a flash. Measure support drift at a declared sample rate and across the whole planted interval. Do not claim a complete motion study from this half-second strip.

Prompt: “Use current R6 rules, study106 and study95. Direct a two-on-one exchange with distinct attacker intentions, clear support changes and an explicit defender turn. Compare held poses with runtime jitter. Use Eclipse for the performance and camera; add Forge accents after the body-only review. Provide source timestamps, uncertainty and fixed-camera evidence.”

Related production check: [110 R6 twitch diagnosis - authored snaps versus animation blending](110%20R6%20twitch%20diagnosis%20-%20authored%20snaps%20versus%20animation%20blending.md).
