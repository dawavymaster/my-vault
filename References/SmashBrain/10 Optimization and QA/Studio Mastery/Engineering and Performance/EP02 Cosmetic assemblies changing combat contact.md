---
title: "Cosmetic assemblies changing combat contact"
date: 2026-10-25
tags: [smashbrain, research, engineering, physics, contact]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Cosmetic assemblies changing combat contact

## Production question and evidence

An unchanged punch starts pushing the attacker sideways after a costume update. The animation file may be innocent. Roblox treats an assembly as a single rigid body, chooses an assembly root, and applies an impulse to the assembly. Anchoring changes assembly behavior, and multiple anchored parts can split it. The ownership documentation also describes ownership changes caused by anchoring and unanchoring. Sources: [Assemblies](https://create.roblox.com/docs/physics/assemblies) and [Network ownership](https://create.roblox.com/docs/physics/network-ownership), Roblox Creator Hub, accessed 2026-10-25. The investigation below is original engineering guidance, not a diagnosis of the live game.

## Original SMASH adaptation

Treat a costume import as a possible physical change until its configuration proves otherwise. A decorative shoulder item, sword sheath or backpack can alter collision participation, mass distribution, assembly connectivity or the chosen root. A visual comparison alone misses those differences. Conversely, a changed root does not automatically prove a bug; it identifies a variable to measure against the intended rig contract.

Create a compact before/after assembly report for the same hero and pose: connected parts, root identity, anchored state, mass-related settings, collision/query participation, relevant constraints and intended physical role. Distinguish real physical props from nonmesh spatial effects. A hammer that must exist physically has different requirements from a flash attached to a fist. Do not “fix” all additions by deleting their geometry or making every part noncollidable without understanding what gameplay uses it.

The useful experiment holds the move, input timing, target, terrain and camera constant. Run the approved baseline costume and candidate costume through the same isolated reproduction. Observe both attacker and target motion, because a contact that moves the attacker can look like target knockback failure from one camera. Compare approach, contact, recoil and recovery rather than only the strongest impact frame. The current rigid R6 proportions and approved movement are invariants in this comparison.

## Concrete decision example

Suppose a new wrist prop extends beyond the intended fist contact zone. At close range, it physically touches the target before the authored damage window. The visual symptom is a small sideways bump followed by the real impact. Increasing animation smoothing would hide neither the early collision nor its authority consequences. First establish whether the prop is meant to participate in physical collision. If decorative, propose an explicit collision policy for that class of prop and test the result against interactions that depend on spatial queries. If functional, the move's collision envelope and choreography need a deliberate redesign rather than an incidental import setting.

Another case is a cinematic anchor operation that includes an unintended limb or accessory. When released, the assembly and ownership state differ from entry. The right review compares the complete entry and exit state and handles cancellation as a separate path. A successful happy-path release is insufficient if death, a streamed target or interrupted cutscene leaves part of the body anchored. Do not infer that an unanchor operation restored every prior property automatically.

## Failure signatures and acceptance

Failures include skin-dependent knockback distance, a small pre-impact shove, a limb rotating around an unexpected center, physics ownership oscillation after a cinematic, and a character that becomes immovable only after cancellation. Acceptance requires the candidate to preserve intended collision roles and approved travel behavior across the selected costume matrix. Any mass or root change should be explained and accepted, not merely absent from a screenshot.

Use paired traces and video: physical state explains possible causes; footage establishes whether the intended contact and silhouette survived. One without the other invites false confidence. Preserve the same capture frame rate and playback speed for comparison. Document differences in device, server mode or network conditions rather than treating incomparable trials as an improvement.

No assembly inspector or live reproduction was run for this study. A later authorized implementation task should first inspect current scripts and import settings, because vault descriptions may be stale. The initial correction should be narrowly scoped to the changed prop or cleanup path and retain a reversible baseline.

## Claude task prompt

“Investigate a costume-dependent contact regression. Compare assembly composition, root, anchoring and collision roles before editing animation. Produce a paired physical-state and visual evidence sheet. Preserve the approved R6 body, BZ1 locomotion and flying set. Explain why each proposed property change addresses the observed contact, and list interactions that must be rechecked.”

Related: [EP01 Authority epochs after a predicted impact](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [EP05 Directed jump arcs without global gravity changes](EP05%20Directed%20jump%20arcs%20without%20global%20gravity%20changes.md), [EP03 R6 twitch from competing pose writers](EP03%20R6%20twitch%20from%20competing%20pose%20writers.md), [Batch index](INDEX.md)
