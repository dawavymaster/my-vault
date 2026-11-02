---
title: 79 R6 twitch diagnosis - animation ownership before extra keyframes
date: 2026-10-26
tags: [R6, animation, diagnostics, scripting, principles]
evidence: sampled-images-primary-documents-original-exercises
implementation_tested: false
---

# 79 R6 twitch diagnosis - animation ownership before extra keyframes

## Verified engine distinctions

Official [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) definitions, saved in [primary025](../Records/primary025.json), distinguish priority, current weight and target weight. Higher-priority tracks override lower-priority tracks on shared joints; same-priority influence blends by weight. Weight changes fade over time. Stopped does not establish that a fading track has ceased influencing the pose; Ended covers completion of that influence. Compare floating values with an appropriate tolerance rather than assuming exact equality.

Official [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D) definitions explain that Animator commonly overwrites Transform between PreAnimation and PreSimulation, and that Transform is not replicated. These are API facts, not a diagnosis of the live SMASH project. A custom joint writer, an Animator track and an approved locomotion layer may compete unless ownership is explicit. No Studio script was changed or tested in this session.

## A controlled diagnostic

Capture the same short action in three conditions: isolated authored animation, approved locomotion plus that action, and the full intended controller stack. Compare the first bad frame. If only the full stack twitches, adding more animation keys is unlikely to solve the underlying ownership problem. Log active track names, priorities, target/current weights and relevant custom joint writers at that point. Document channel ownership before proposing a correction.

The [Yahy portfolio](https://yahy-portfolio.carrd.co/) describes an upper-body M1 sequence designed to leave lower-body locomotion available until a finisher. That is a creator-described design choice; its embedded video was not viewed. It supports investigating channel separation, not claiming this particular animation has good footwork. Do not change approved movement merely because another animator uses a different layering scheme.

An Animation Mentor [practical tips article](https://www.animationmentor.com/blog/7-things-all-animators-need-to-start-or-stop-doing-right-now/) discusses whole-body planning, weight shift and stabilizing the head. Its forceful advice about changing controls should not be turned into a requirement to add random motion to every joint. A deliberate hold can be correct. Preserve the distinction between coordinated body mechanics and perpetual movement.

## Twelve principles translated into a rigid R6 review

1. Squash and stretch: compress and extend the pose through root/torso relationships; keep the six rigid body parts intact.
2. Anticipation: show preparation in a direction that clarifies the coming action.
3. Staging: keep the striking limb, target and support readable in the intended view.
4. Straight ahead and pose to pose: block the major ideas, then explore continuous secondary effects where useful.
5. Follow through and overlapping action: let head, torso and whole arms settle at purposeful offsets, without invented elbows.
6. Slow in and slow out: shape spacing around changes of intention; avoid easing every fast impact into softness.
7. Arcs: inspect hand, head and root trajectories for unwanted corners or flips.
8. Secondary action: reinforce the main idea with a glance or guard adjustment that does not steal attention.
9. Timing: choose readable holds, accelerations and recovery durations independently of export frame rate.
10. Exaggeration: amplify the pose, contrast or spacing serving the action; do not amplify unintentional jitter.
11. Solid drawing: translate this into coherent three-dimensional volume, balance and overlap in multiple views.
12. Appeal: create a clear, characteristic action with purposeful shape and rhythm, not maximum detail everywhere.

## Acceptance and efficient prompting

Ask Claude for a one-page ownership table and a five-pose action sheet before requesting polish. Record support as planted, pivoting, sliding or airborne. A planted foot should remain stable in world space within a measured tolerance appropriate to the shot; report the tolerance and observed error instead of promising zero sliding. When a foot intentionally pivots, specify its pivot and show the weight transfer. Review at normal speed, then at slower speed, with fixed and moving cameras separately. These checks are proposed and not run here.

Use current dated owner combat exceptions rather than historical G-only shorthand. New visual timing must not silently alter server damage, movement authority or stun rules. See [review packet design](76%20Shot%20review%20packets%20-%20reduce%20rework%20without%20pretending%20expertise.md).
