---
title: Audit R6 combat animation with reproducible evidence
date: 2026-10-17
tags: [r6, combat-animation, quality, claude, production-lab]
status: researched-production-guidance
evidence: primary-text-and-existing-vault
implementation: false
native_tested: false
media_viewed_for_this_note: false
scope: isolated-original-exercise
---

# Audit R6 combat animation with reproducible evidence
## Evidence and the standard of proof

“Make the animation perfect” does not identify a repair. A useful review names the exact phase, view, symptom, likely boundary, and evidence needed to confirm improvement. This note proposes a repeatable quality audit for Claude and human reviewers. It is a workflow specification; no animation asset, native runtime, network session, or continuous footage playback was tested while writing it.

Animation Mentor's [written summary of Nicholas De Lotto's polishing tutorial](https://www.animationmentor.com/blog/tutorial-how-to-polish-your-animation/) presents polish as refinement of an established performance, including technical cleanup, continued reference use, and evaluation in motion. The embedded tutorial was not watched here. The audit below is original and maps only applicable ideas to a rigid R6 destination, without importing the source rig's extra articulation.

## Begin with a bounded claim

State what the current revision is supposed to improve. “Reduce the planted-foot slide during the first punch's preparation” is testable. “Upgrade everything to AAA” is not. Record the exact asset or scene revision, destination rig, viewing setup, and input sequence. Preserve the baseline so the reviewer can compare the same event under the same conditions after a repair.

Read the current vault rules, owner preferences, relevant animation notes, and the move's actual contract before editing. The vault is a reference system, not proof that an agent has learned every file or watched every stored video. Select the sources needed for the specific defect and create a receipt stating what was read, which frames were inspected, or which playback interval was reviewed. A thumbnail cannot establish timing, and a downloaded file cannot establish any visual conclusion by itself.

Inspect the actual rig and animation ownership before assigning a diagnosis. Classic R6 has rigid limbs and torso; do not request elbow, knee, wrist, ankle, or articulated-spine corrections unless the real destination hierarchy contains those channels. Preserve approved Loco190 locomotion, Theme089/Inked Steel UI, and the G-only opponent control-denial rule. Research and critique do not authorize live-game changes.

## Locate the first boundary that fails

Separate the source authoring scene, exported file, imported editor preview, local runtime, and remote observer result. Each stage can introduce a different discrepancy. If the source preview already has a foot slide, changing network behavior will not solve that original defect. If the source is clean and the imported pose differs, compare export hierarchy, transforms, interpolation, and destination proportions before reanimating the performance blindly.

When implementation is authorized, isolate track and procedural ownership using the existing animation research protocol. Compare the action alone, approved locomotion alone, their intended combination, and relevant procedural layers independently. Record actual active tracks and weights if the diagnostic tools expose them. Do not infer that a track is harmless because its target weight is zero while a fade is still in progress.

Do not combine several speculative repairs into one revision. Raising priority, changing the fade, adding keys, adjusting root motion, and retiming contact simultaneously can produce an apparent improvement without revealing the cause. Choose the smallest intervention that addresses the observed boundary, then rerun the same specimen. If two repairs are inseparable, explain that dependency explicitly.

## Make contact and support inspectable

For each major action, mark a striking-end witness, a relevant target region, and the support witnesses needed to understand the feet. Use actual rigid geometry and joint transforms. Classify intervals as supported, transferring, airborne, intentionally sliding, or released. A support label must match the intended motion rather than being applied afterward to excuse whatever happened.

Evaluate witness paths together with the whole silhouette. A support witness may remain nearly stationary while the torso twists into a poor shape. An arm endpoint may reach its target while the rigid arm intersects the body. Numeric checks are useful evidence, but they are not a complete artistic judgment. Review contact direction, body commitment, visibility at gameplay distance, and recovery readiness alongside any measurements.

Write measurements with their units and sampling method. If a threshold is an original proposed tolerance, say so before testing. Do not invent precise slip values or claim a frame-perfect contact from a low-resolution still. When only sampled frames are available, describe the visible poses and the gaps in evidence. Continuous behavior between those samples remains unknown until reviewed.

## Use complementary review passes

Run a normal-speed gameplay-distance pass to judge intention and rhythm. Run a slowed pass to locate the first defective transition. Use a side or three-quarter diagnostic view to expose depth and reach. Add an effects-off pass to verify that the body carries the action, then an effects-on pass to evaluate whether the accents clarify or obscure it. These passes answer different questions; none substitutes for all the others.

Inspect the highest-risk intervals first: entry from an asymmetric locomotion pose, rapid direction change, contact, replant, cancellation, and return to the baseline. A clean middle section can coexist with a severe first-frame pop or final-frame snap. For a looping or repeated action, inspect more than one cycle; an accumulated offset may appear only after repetition. For networked behavior, local success remains local until remote observers are tested.

Distinguish deliberate style from accidental discontinuity. A held pose, sudden spacing change, or sharp directional accent can be intentional. Ask for the semantic reason and compare it against the normal-speed read. A one-frame shoulder reversal with no purposeful action is a candidate defect. Calling it an anime smear or impact frame does not make it coherent, especially when the actual rig cannot deform in the claimed way.

## Produce useful criticism and a repair order

Every criticism should include a location, symptom, consequence, and next test. For example: “During recovery, the attacking leg crosses the support leg in the side view; the return reads as a collision; compare a revised return arc while preserving the contact and duration.” This is an illustrative diagnosis, not an observation from a file reviewed here. It tells the author what to inspect and what must remain stable.

Prioritize structural failures before decoration. Wrong rig assumptions, unreachable contact, conflicting ownership, or broken support should be repaired before subtle overlap or extra effects. Then refine silhouette and rhythm. Only after those work should the review spend time on small secondary accents. This order is a proposed efficiency strategy, not a rule that every project must use identical passes.

Keep a compact defect ledger with status values such as observed, hypothesis, repaired in source, verified in export, verified locally, and verified remotely. Avoid one broad “fixed” flag that hides the boundary of the evidence. A source repair can be real while its destination behavior remains untested. Record remaining risks in concrete terms rather than promising that no bugs remain.

## Claude audit and completion prompt

“Read the current vault constraints and identify the actual asset, rig, move contract, and reference receipts. State one bounded defect to repair. Preserve a reproducible baseline and inspect the first boundary where the defect appears. Use contact and support witnesses where relevant. Review normal-speed gameplay framing, slowed motion, an alternate diagnostic view, and effects-off versus effects-on presentation. Name the exact phase and consequence of every failure. Change the smallest justified set of controls, repeat the same review, and test the affected transitions. Preserve approved locomotion, UI, and G-only opponent control denial. Do not claim that references were watched, that a native test passed, or that a remote observer is correct unless that work actually occurred. Finish with measured improvements, verified boundaries, unresolved defects, and the next required test.”

Completion requires evidence appropriate to the claim. A written proposal can be complete as a proposal. An animation repair is not complete merely because its prompt is long, its reference folder is large, or its isolated editor preview looks attractive. The author must show which real result improved and which integration cases remain unknown.

## Related

- [Punch construction specimen](01%20Build%20an%20R6%20punch%20from%20support%20through%20recovery.md)
- [Kick construction specimen](02%20Design%20rigid-leg%20R6%20kicks%20without%20imaginary%20knees.md)
- [Rhythm comparison specimen](03%20Compose%20anime%20fight%20rhythm%20without%20jitter.md)
- [Source-to-preview fault isolation](../../Animation%20Research/10%20Separate%20editor%20preview%20changes%20from%20runtime%20regressions.md)
- [Three-observer replication proof](../../Animation%20Research/03%20Prove%20animation%20replication%20with%20three%20observers.md)
- [Interruption matrix](../../Animation%20Research/12%20Test%20interruptions%20as%20animation%20state%20transitions.md)
- [Existing falsifiable repair benchmark](../../../R6%20Production/Mechanics/07%20A%20falsifiable%20R6%20animation%20repair%20benchmark.md)
- [Reference-first creation rules](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Current animation quality workflow](../../../Production%20Guides/Animation%20quality%20workflow.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
