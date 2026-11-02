---
title: "08 Blend graphs cannot repair unsupported poses"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 08 Blend graphs cannot repair unsupported poses

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot separates stored animation clips from the graph that blends and transitions between them. Its guide shows filtered blends, one-shot nodes, and time seeking. The selected introductory sections were reviewed. Roblox animation tracks and Eclipse Animator use different interfaces; the valuable distinction is between clip quality, transition policy, and the final evaluated pose.

## Original SMASH exercise

Choose one twitchy R6 transition and inspect its two source clips before tuning blend duration. At the outgoing end and incoming start, compare root orientation, torso lean, rigid leg positions, hand placement, and intended support. If the clips imply incompatible foot contacts, a longer blend may merely produce a slower slide. If both clips are valid but their timing overlaps incorrectly, a transition-policy fix may be sufficient.

Build a short directed sequence with anticipation, contact, follow-through, and control return. Mark which clip owns each body region and when. Test a normal completion, a permitted interruption, and an actor replacement. A partial-body overlay must not unintentionally override the leg support needed by the base pose. A cosmetic effect marker must not keep an obsolete animation active after its action ends.

Review the evaluated result at normal speed from the gameplay camera and from a fixed diagnostic side view. Use slower playback to locate the first support break, not as the only evidence of quality. The user's complaint concerns what animation looks like in motion; a pose sheet or mathematically smooth curve is incomplete evidence.

## Preserve the actual rig and direction

R6 has rigid limb segments. Do not transfer a humanoid blend graph that assumes elbow, knee, wrist, or ankle joints the rig does not possess. Express weight through root, torso, shoulder, hip, contact placement, and timing. Keep the approved BZ1-based default locomotion and unchanged flying characters. An ability recovery should be authored to hand control back to those systems rather than replacing them to conceal a mismatch.

Cutscene pacing also remains a directing decision. A forty-second sequence is not improved by stretching every blend evenly. Give each shot an intention, allow anticipation and reaction to read, and vary the rhythm according to the action. The transition graph implements the direction; it should not accidentally become the director through default timers.

## Acceptance and Claude prompt

A pass identifies whether the defect originated in clip posing, clip timing, transition ownership, or action lifetime. It shows the corrected normal-speed transition and the interruption variant. It does not claim that a static graph validates footwork or cinematic appeal.

“Inspect the two source clips and the evaluated transition separately. Mark support contacts and body-region ownership, then reproduce completion and interruption in a short fixture. Preserve the real R6 rig and approved locomotion. Use Eclipse Animator for the authored animation workflow where available, and judge the result against a named visual reference at normal speed.”

Source: [Godot 4.7 reference](../Reference/tutorials/animation/animation_tree.md). Review scope: First 7000 source characters: AnimationTree/AnimationPlayer roles, graph types, filters, OneShot, and TimeSeek.

Related: [Bridge index](INDEX.md) · [10 Retargeting requires more than matching bone names](10%20Retargeting%20requires%20more%20than%20matching%20bone%20names.md) · [04 AI navigation does not animate the fighter](04%20AI%20navigation%20does%20not%20animate%20the%20fighter.md) · [Library index](../INDEX.md).
