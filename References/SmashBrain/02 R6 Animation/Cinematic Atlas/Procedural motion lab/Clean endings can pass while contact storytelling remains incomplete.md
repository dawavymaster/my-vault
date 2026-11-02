---
title: "Clean endings can pass while contact storytelling remains incomplete"
tags: [research, vfx, procedural-motion, offline-experiment]
date: 2026-10-16
status: executed-offline-study
implementation: false
offline_executed: true
---

# Clean endings can pass while contact storytelling remains incomplete

The [4.4 output guide](https://docs.blender.org/manual/id/4.4/render/output/properties/output.html) documents image output. The ending and sampling claims below come from the actual numeric and decoded-image checks.

The numeric model explicitly becomes inactive at the beginning and at or after 1.25 seconds. Its width envelope returns exact zero at the ending, and the Blender adapter hides both ribbon surfaces and core curves. This avoids relying on a nearly zero width to make residual geometry imperceptible. The tests checked negative time, the exact ending and a later time for each timing variant. All three reported no visible effect and zero ending width. The rendered first and last images also matched pixel-for-pixel after decoding, confirming that this fixture returned to its empty baseline.

That is a meaningful cleanup result, but it is not a complete attack presentation. The same model reaches normalized path position one only as the envelope becomes zero. Consequently, the construction has no separately authored target-contact event. The contact sheet shows a green segment approaching the right marker and then disappearing, with no impact flash, transfer joint, surface response or target reaction. The source and target endpoints are mathematically correct, yet the viewer receives little evidence of what happened when the energy arrived. This is a useful example of a technical invariant passing while an artistic question remains unresolved.

A future revision should first decide whether the ribbon is a traveling projectile, a brief connecting arc or merely an ornament around another action. A projectile needs a visible arrival or another clear contact cue tied to the approved event. A connection may need both endpoints present for a meaningful interval. An ornament may need neither, but should not falsely imply a damaging path. Adding a large explosion before answering that question would obscure the uncertainty rather than resolve it. The current study intentionally does not choose damage, knockback or a control effect.

The frame-rate test is similarly narrow. Evaluating the analytic state at sixteen common timestamps represented by 24 Hz and 60 Hz sampling produced a maximum coordinate difference of zero. This establishes agreement at shared absolute times. It does not establish equal perceived smoothness between those times, robust handling of an engine hitch or correct event ordering under network delay. No accumulation-based simulation was involved, and no runtime update loop was exercised. A later adapter would need explicit event ownership and lifecycle checks of its own.

The next useful visual experiment would separate arrival time from disappearance time while leaving the path and seed unchanged. It could reserve a short, bounded contact phase and then compare a clean dissipation with an immediate cancellation. That experiment should retain the current empty-baseline image check while adding a question about visible arrival. Keeping both checks prevents an appealing contact flourish from leaving residue indefinitely, and prevents a technically clean ending from being mislabeled as a finished cinematic or combat effect. Approved locomotion, UI and G-only control restrictions remain outside this decorative experiment.

Evidence: [Decoded-image checks](Artifacts/image-validation.json) · [Ending and sample checks](Artifacts/numeric-tests.json) · [Full sampled sequence](Artifacts/ease-in-out-contact.png)

Related: [Lab index](INDEX.md) · [Timing variants reveal the difference between parameter speed and spatial speed](Timing%20variants%20reveal%20the%20difference%20between%20parameter%20speed%20and%20spatial%20speed.md) · [A rendered ribbon is evidence of construction rather than production readiness](A%20rendered%20ribbon%20is%20evidence%20of%20construction%20rather%20than%20production%20readiness.md) · [A geometry-only correction opens dark gaps between energy strands](A%20geometry-only%20correction%20opens%20dark%20gaps%20between%20energy%20strands.md) · [Earlier design study: Interrupted effect endings as authored states](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Interrupted%20effect%20endings%20as%20authored%20states.md)
