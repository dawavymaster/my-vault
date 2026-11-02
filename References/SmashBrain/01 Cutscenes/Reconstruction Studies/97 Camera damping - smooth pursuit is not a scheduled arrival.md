---
title: 97 Camera damping - smooth pursuit is not a scheduled arrival
date: 2026-10-26
tags: [cutscenes, camera, Eclipse, timing, engineering]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 97 Camera damping - smooth pursuit is not a scheduled arrival

## Verified API scope

The official [TweenService SmoothDamp reference](https://create.roblox.com/docs/reference/engine/classes/TweenService#SmoothDamp) describes a critically damped spring-like transition. It accepts current value, target, velocity, smoothing time and optional maximum speed and delta time, returning a new value and velocity. The returned velocity is carried into the next update. Supported types include numbers, vectors and CFrame. Smoothing time describes the response rather than promising an exact shot endpoint. Selected official definitions are preserved in [primary evidence027](../Records/primary027.json); no engine execution is claimed.

This distinction matters when a shot must land on a particular frame. A chase camera can react continuously to a moving subject, while an authored reveal may need a predetermined composition at the contact beat. Treating a reactive filter as an exact timeline curve can produce a camera that is still catching up when the action should be readable.

## Original two-mode camera contract

For an authored Eclipse shot, define start pose, destination composition, duration, focus of attention and the beat that requires arrival. Evaluate the subject's screen position at that beat. For a reactive follow shot, define permitted lag, framing bounds, update phase and reset behaviour. The two modes can coexist in a sequence, but the transition between them needs an explicit handoff rather than an accidental state carry-over.

A cut is a discontinuity by design. If a smoothing state from the previous shot is retained, the new shot may travel through unwanted space before settling. Decide whether to reset current value and velocity at a cut, preserve a deliberately continuous state, or blend through an authored bridge. This is an implementation proposal to test, not a claim about Eclipse's internal camera code. Do not overwrite plugin internals to implement an unverified assumption.

Follow motion can also hide animation defects. A camera attached too closely to the attacker may make a sliding support foot look stable because both drift together. Keep a fixed witness view during animation review. Conversely, a carefully animated actor can appear twitchy if camera updates and character updates are out of phase. Inspect actor transforms, camera transforms and sampled screen positions separately before adding more keys to the rig.

## Evaluation exercise

Create a test subject with four segments: steady travel, a deliberate stop, a sharp turn and a discontinuous reset. Run an authored camera path and a reactive follow candidate as separate variants. At each transition, record subject screen position, camera distance and settling behaviour. Compare several actual frame rates and include a simulated long frame if the test harness supports it. Report the harness conditions; do not infer production behaviour from a mathematical substitute for the engine.

For a cinematic contact, add a frame-specific requirement such as keeping both contact participants within an agreed screen region. That region is an artistic test criterion, not a universal constant. A perfectly smooth camera that crops the receiving character fails the shot. A purposeful cut that restores the relationship can be better than a long drift with no information gain.

## Compact Claude instruction

“Retrieve study97, current camera/tool rules and the relevant shot brief. Decide whether the shot requires scheduled arrival or reactive following. Preserve and reset smoothing state intentionally. Show subject framing at the key beat, a fixed witness view and the cut/skip restoration path. Use Eclipse for authored cinematics; treat any runtime follow implementation as a separately tested component. Do not equate smoothTime with exact arrival time.” Link [93 Exposition with images - machines and remembered spaces](93%20Exposition%20with%20images%20-%20machines%20and%20remembered%20spaces.md) for information-driven camera choices and [91 Snow arena - hold the contact and explain the distance](91%20Snow%20arena%20-%20hold%20the%20contact%20and%20explain%20the%20distance.md) for contact framing.
