---
title: Diagnose twitching before adding hit stops
date: 2026-10-17
tags: [animation, r6, jitter, hitstop, diagnosis]
status: research-and-production-guidance
implementation: false
---

# Diagnose twitching before adding hit stops

## A sharp action and a twitch have different causes

The owner's complaint is a visible defect report, not a request to make every movement slow. A deliberate snap advances the action toward a readable pose. A twitch often reverses direction without a cause, repeats near a boundary, or shifts a body part while the supposed support remains unchanged. This distinction is an original diagnosis framework. It must be tested against the actual clip rather than inferred from a script name or from the word “anime.”

Animation Mentor's anticipation article explicitly discusses a common timing error: a target reacting before a punch reaches it. It supports checking causal order, not adding a large windup to every attack. [Anticipation and unintended anticipation](https://www.animationmentor.com/blog/anticipation-the-12-basic-principles-of-animation/). Reference research cannot determine whether the present game's defect comes from source keys, rig conversion, overlapping tracks, scripted transforms, network correction or camera motion. Those remain hypotheses until isolated.

## Isolate the moving layer

Review the same action first with a fixed camera and effects disabled. If the body twitch remains, compare the source animation, imported asset and runtime playback. A source that is already wrong should be corrected there. A clean source and bad import suggest conversion or baking. A clean isolated imported track but bad gameplay result suggests blending, competing writers, root ownership or runtime state changes. Record these as branches of an investigation, not as a guaranteed explanation.

Next enable root travel while retaining the fixed camera. A stable local pose can look unstable when root travel abruptly changes. Then enable intended camera motion without shake. Finally restore effects, shake and secondary motion one category at a time. Each comparison should retain the same time range and framing where practical. It is much easier to identify an unwanted reversal when three unrelated changes have not been added at once.

Plot or inspect the relevant path around the defect. Do not just smooth every curve. A passing frame may reveal an Euler representation jump, a short overshoot, a discontinuous state transition or a collision with another track. The vault already contains saved examples where extra bake keys did not cure a rotation discontinuity. Use that evidence to challenge the idea that dense keys automatically mean fluid motion. Preserve intended sharp spacing; remove accidental excursions.

## Hit stops require an explicit contract

A cinematic impact accent is a proposed visual treatment with a beginning, end and affected layers. Decide whether the authored actor pose holds while particles continue, whether the camera settles, and whether the trail history should continue accumulating. A blanket pause of every layer can turn an impact into an apparent dropped frame. A flash with no pose or causal contact is equally weak. Compare versions with the accent disabled to confirm it improves the action rather than disguises a problem.

For SMASH, do not implement hit stop by freezing a live target, anchoring its root, denying input or adding an unapproved control lock to an ordinary move. The G-only control-denial rule remains binding. Visual staging is not automatic authorization to change gameplay authority. If the proposed accent requires a mechanical freeze, report the dependency and retain the current behavior until the owner explicitly changes that rule.

## Rejection criteria and focused prompt

Reject a result that contains an unmotivated direction reversal, a foot that moves during a declared plant, an impact reaction before visible contact, or a repeated transition pop. Also reject a “fix” that simply lengthens the entire sequence and removes its force. Require evidence of the identified defect before and after correction at normal speed, then targeted frames that explain the change.

“Diagnose this twitch before decorating it. Identify the first observable bad interval, the body part and the likely layer. Prove or disprove the hypothesis with an isolated comparison. Preserve deliberate sharp poses and approved controls. Add no hit stop until the raw motion reads. If playback or runtime testing is unavailable, label the result an authoring proposal and state exactly what remains unverified.”

Related: [Direction and VFX index](INDEX.md), [Anime rhythm](Anime%20rhythm%20on%20a%20rigid%20R6%20body.md), [Whole-attack effect timing](Animate%20the%20effect%20across%20the%20whole%20attack.md), [Animation quality workflow](../../../02%20R6%20Animation/Production%20Guides/Animation%20quality%20workflow.md).
