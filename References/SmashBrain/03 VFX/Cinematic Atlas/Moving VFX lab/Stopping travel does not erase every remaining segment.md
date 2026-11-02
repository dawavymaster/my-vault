---
title: "Stopping travel does not erase every remaining segment"
date: 2026-10-16
tags: [vfx, motion, trail, offline-experiment]
status: offline-tested-runtime-untested
---

# Stopping travel does not erase every remaining segment

The effect has several ending times, and they answer different questions. The source reaches the end of its path at 0.700 seconds. Its cyan head then fades for forty milliseconds, becoming absent at 0.740. The last blue segment was born earlier, at 0.675. With the short lifetime it expires at 0.795; with the long lifetime it expires at 0.975. A single undifferentiated duration would hide these relationships and make cleanup decisions harder to review.

Direct images at 0.825 seconds show the distinction. The short effect has no remaining pixels. The long effect has six living segment records and a faint blue residual shape, while the head is already gone. At 0.950, one long-lived record remains, but its alpha is so low that the mark is barely visible in the diagnostic. This is why a record count and a visual footprint should both be reported. Neither a nonzero count nor a tiny alpha sum proves that a player can meaningfully see the remaining effect.

The audit evaluates the exact final-death timestamp for each variant and finds no residual image pixels. Additional evaluations at one second and later are blank. These checks establish cleanup in the analytic model, including the boundary where floating-point arithmetic can otherwise leave a record alive for an unintended instant. They do not verify deletion of an engine instance, release of a pooled object, disposal of a connection or a GPU resource. The renderer is a pure offline image evaluator and owns none of those runtime resources.

The current official Trail source documentation distinguishes disabling new segments from immediately clearing existing history. Lifetime governs how long old segments survive; Clear removes existing segments. That documented distinction is useful for a later implementation, but this study did not call those APIs. The authored effect chooses natural aging after emission stops. A cancellation, teleport or object reuse might require a different choice, and that choice must be named rather than inferred from normal completion.

For a future move, define a small lifecycle ledger: travel interval, emission interval, head visibility interval, last possible residue time, and reset behavior. If a cinematic ends while residue is still visible, decide whether that residue belongs in the restored gameplay view. If a pooled emitter moves to another character, prevent old history from linking the two locations. Conversely, clearing too early may erase the intended final arc. The correct decision depends on what the effect is communicating, not on a universal preference for immediate deletion.

An AI cleanup review should test normal completion and at least one deliberate interruption separately. It should state which resources exist and which checks were actually executed. In the current lab, only the normal analytic ending is tested; interruption and reuse remain proposed work. The G-only control rule remains intact because this research does not freeze, anchor, drag or deny input to any player. The useful result is a precise ending contract for an original visual study, not a claim that all runtime cleanup or gameplay cancellation paths have already been solved.

Evidence: [Recorded ending times](Artifacts/experiment.json) · [Exact-death checks](Artifacts/independent-audit.json) · [Official Trail lifetime and clearing behavior](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Trail.yaml)

Related: [A deposited segment belongs to its birth position](A%20deposited%20segment%20belongs%20to%20its%20birth%20position.md) · [Clearing trail history at discontinuous movement](../../Development%20Studies/VFX%20production/Clearing%20trail%20history%20at%20discontinuous%20movement.md)
