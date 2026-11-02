---
title: Transition ownership before curve polishing
date: 2026-10-24
tags: [animation-studio-methods, r6, transitions, diagnosis]
status: original-proposed-exercise
implementation: false
---

# Transition ownership before curve polishing

Related: [Study index](INDEX.md) · [Entry and exit](03%20Entry%20and%20exit%20pose%20compatibility.md) · [Handoff](08%20Blender%20and%20Eclipse%20handoff%20acceptance.md)

Evidence basis: [Naughty Dog's GDC 2021 presentation](https://www.naughtydog.com/blog/naughty_dog_at_gdc_2021). Read the bounded [source capsule](SOURCES.md#naughty-dog-motion-matching) for the source's findings and review scope. Everything below is an original proposed SMASH exercise, not a reconstruction of Naughty Dog's engine.

## Question this exercise answers

Does a twitch originate in authored motion, the transition between motions, or competing systems? The answer determines who should fix it. An animator can repeatedly smooth the right-looking channels while a second runtime writer recreates the same discontinuity. Conversely, a clean runtime state cannot repair a badly staged key pose. Start by locating the first stage where the output diverges from the intended motion.

Use one short attack and one transition from approved movement. Current owner preferences select the BZ1 movement pack as the default, with flying characters unchanged. The exercise must work around that approved baseline; it does not authorize replacing locomotion. Preserve the original take and collect a normal-speed capture before any edit.

## The ownership ledger

For root translation, root facing, torso pose, left and right limbs, prop grip and camera, list the intended owner during preparation, commitment, contact and recovery. Ownership means the system responsible for the final value in that interval. If two contributors intentionally blend, state the relationship. A blank or contradictory cell is an investigation target, not proof of a bug.

Next make three comparisons: the attack alone, the intended transition in the editor, and the same transition in the game when implementation testing is authorized. Keep camera and playback speed comparable. If the attack alone twitches, inspect keys and coordinate spaces. If only the transition fails, inspect compatibility and blend contribution. If only gameplay fails, inspect animation state, root updates and correction behavior before adding keys.

For each test, record the first visible error and the immediately preceding state. A late camera shake can make an earlier body motion feel wrong; a root correction can make a sound seem mistimed. The event order helps avoid treating downstream symptoms as independent defects.

## Worked diagnostic drill

Suppose the torso rotates toward contact, reverses for one visible interval, then resumes. Candidate A is an unintended authored rotation path. Candidate B is an outgoing movement track briefly regaining influence. Candidate C is a change of parent space. Inspect the attack alone to challenge A, then isolate the transition contributors to challenge B, then compare the transforms around the space change to challenge C.

Do not alter all three at once. If removing one contributor eliminates the reversal, that supports an ownership diagnosis, but the final solution still needs a valid transition back to movement. An isolated fix that leaves the character locked in the attack pose is incomplete. Record which comparison actually supported the diagnosis.

R6 needs deliberate whole-limb and torso motion. Do not invent elbow or knee controls to compensate for a discontinuity. The visible support foot should be tracked at a consistent sole point, with intentional pivots distinguished from unwanted sliding. A body part's center moving during a pivot does not alone prove foot drift.

## Animator and engineer prompt

“Inspect the baseline transition and identify the first diverging frame interval. Build an ownership ledger for root, torso, limbs, prop and camera. Name two competing causes and one comparison that could disprove each. Correct only the supported cause, preserve approved movement and replay entry, contact, recovery and interruption under the same conditions.”

## Pass, fail and evidence limits

Pass the diagnostic gate when the failing stage and responsible contribution are supported by a reproducible comparison. Pass the revision gate only after both entry and return work in the tested conditions. Fail when the fix is a blanket smoothing pass, a larger effect hiding the discontinuity, or a higher priority assigned indiscriminately to every action.

A smooth offline preview does not prove networked playback. A curve plot does not prove appealing motion. Save the baseline, revised take, tested conditions and remaining unknowns. No animation clip, plugin session or runtime behavior was tested while writing this study.

## Useful connections

- [Existing Eclipse twitch diagnosis](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20curves%20contacts%20and%20twitch%20diagnosis.md)
- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Contact correctness versus clarity](../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/03%20Separate%20contact%20clarity%20from%20correctness.md)
