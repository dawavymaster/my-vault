---
title: Entry and exit pose compatibility
date: 2026-10-24
tags: [animation-studio-methods, r6, transitions, pose-compatibility]
status: original-proposed-exercise
implementation: false
---

# Entry and exit pose compatibility

Related: [Study index](INDEX.md) · [Ownership](01%20Transition%20ownership%20before%20curve%20polishing.md) · [Handoff](08%20Blender%20and%20Eclipse%20handoff%20acceptance.md)

Evidence basis: [Insomniac's Concrete Jungle Gym presentation](https://media.gdcvault.com/gdc2019/presentations/Sheahan_Doug_ConcreteJungleGym.pdf) and [Naughty Dog's motion-matching presentation](https://www.naughtydog.com/blog/naughty_dog_at_gdc_2021). See the compact [source capsules](SOURCES.md). The compatibility worksheet and tests below are original SMASH proposals.

## Question this exercise answers

Which neighboring actions can join a clip without an unexplained pose or momentum jump? A beautiful action viewed from rest can be unsuitable after a sideways approach, a turn or an interrupted previous attack. Endpoints alone are insufficient: two clips can share a similar pose while moving in opposite directions at the join.

Define entry and exit envelopes for a proposed action. Record facing, torso inclination, support foot, whole-limb placement, prop orientation, root displacement convention and approximate direction of motion. Include both the pose and how the body is approaching it. These are content descriptions, not a mandate to implement motion matching.

Use the approved BZ1 movement baseline for relevant grounded entries, and leave flying characters' established movement unchanged. Record the precise baseline revision. A generic stand pose borrowed from another rig does not establish compatibility with the current character's approved animation.

## Worked compatibility matrix

Create rows for standing, forward approach, lateral approach, recent turn and approved prior action. Create columns for action start, normal end, interruption and return to movement. Mark cells as reviewed, incompatible or untested. Never fill the matrix with a single global smooth-blend assumption.

For a right-hand punch, a standing entry may place the right shoulder behind the torso. A lateral approach may already have that shoulder forward. Reusing exactly the same opening can create a visible backward snap before the punch. Possible remedies include an alternate entry, a compatible preparation interval or a better choice of transition point. The correct choice depends on permitted responsiveness and actual runtime architecture.

Avoid silently adding a long input delay to make a pretty transition possible. If a visual solution requires delaying an approved action, that is a gameplay tradeoff requiring explicit review. Likewise, do not teleport the character to match a cinematic endpoint. The animation's contract must acknowledge the game state it receives.

## The three-pose witness

For every risky join, preserve a sample just before the join, at the join and just after it, plus a continuous clip. Compare world-space root and support contact, then inspect limb orientation. The still samples locate a discontinuity; the continuous clip establishes how the transition actually feels. A smooth numerical interpolation can still produce a weak or indecisive gesture.

Test the exit with continued movement input and with no movement input where permitted. Check whether the action returns to a coherent stance or leaves a stray arm pose. Include a canceled or interrupted path if the approved action supports one. Completion-only reviews miss many visible production failures.

## Animator prompt and evidence

“Build the compatibility matrix for this action using the actual approved entry states. For each failing cell, identify whether pose mismatch, velocity mismatch, contact mismatch or ownership explains the artifact. Preserve the action's permitted timing. Show a narrow corrective candidate and a continuous before/after comparison with the same camera.”

Save the matrix beside the take, with actual filenames and revisions. Keep failed candidates when they explain a rejected tradeoff. An authoring library becomes useful when the next task can find a compatible transition quickly, rather than treating every animation as an unrelated clip.

## Failure signatures and acceptance

Fail when a transition relies on a hidden reset pose, when a prop changes grip at the join, or when a plant slides because both clips assume ownership of the same world contact. Fail when the exit abruptly restores an old locomotion pack or changes flying behavior. A pass means the named matrix cells have been inspected and their criteria met; untested cells remain visibly untested.

No claim is made that Roblox or Eclipse automatically selects these transitions. Any selection or data format must be verified separately. This study contains no runtime implementation and no motion review of an actual SMASH clip.

## Useful connections

- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Eclipse curves and contacts](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20curves%20contacts%20and%20twitch%20diagnosis.md)
- [Turn and deceleration](04%20Turns%20and%20deceleration%20as%20body%20decisions.md)
