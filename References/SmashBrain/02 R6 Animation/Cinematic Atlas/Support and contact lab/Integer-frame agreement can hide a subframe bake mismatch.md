---
title: "Integer-frame agreement can hide a subframe bake mismatch"
tags: [research, animation, cinematography, contact, ai]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# Integer-frame agreement can hide a subframe bake mismatch

The saved bone rig and its baked render proxies agree at the authored integer frames. A fresh Blender process reopened both variants, evaluated frames in reverse order and compared all bone heads and tails against the original records. The recorded integer-frame point difference was zero in this run. Proxy endpoints also remained within a very small numerical tolerance of the evaluated bones. These checks establish reproducibility at the tested frames, not continuous equivalence between them.

Five additional fractional-frame probes exposed a different result. The largest proxy-to-bone endpoint discrepancy was approximately 0.00598 scene unit for the planted variant and 0.00477 for the following variant. The proxies interpolate their baked transforms while the bone chains are evaluated through IK. Those are different operations between samples. Matching them at every integer frame does not force them to follow identical paths at fractional times.

The experiment retains this discrepancy as a measured limitation. It is not silently rounded to zero, converted into an unspecified physical unit or called an export failure. The scene uses its own authored scale, and no Roblox stud mapping has been established. Whether the difference would matter depends on the visible size of the character, the output camera, the tolerance required by the contact and the downstream evaluation method. No motion-blur render or engine import was tested in this pass.

A production bake should declare the evaluation domain. If a pipeline only samples integer frames for a preview, it can pass that limited test. If the renderer evaluates subframes for blur or the destination engine interpolates differently, additional checks are required. A blanket statement that a bake 'matches' is incomplete without the frame range, sample schedule, coordinate space and tolerances. The purpose of these fields is to make the result interpretable, not to create a large checklist without evidence.

For a future refinement, compare alternative representations while holding the intended trajectory fixed. One option is to render directly from the evaluated rig. Another is to increase the bake sampling density or use a representation whose interpolation better matches the target. Each choice has storage, editing and runtime implications. The current study does not select a universal winner, because it has not executed those alternatives or tested their effect in Roblox.

The negative-control lesson applies here too. A validator should include at least one intentionally perturbed transform or sample so that the comparison is known to detect a meaningful difference. Passing every original frame is useful only if the test would fail when the wrong artifact is supplied. The present fresh-process check compares actual saved bone data and proxy endpoints; the separate unreachable-target test verifies the fixed-length boundary. These are distinct checks and should not be combined into a fabricated animation score.

For AI authoring, request an honest residual report rather than an assertion of perfect export. Preserve both the source rig and the tested bake, identify the exact discrepancy, and state the next test needed. This lets another animator or assistant continue from evidence instead of repeating a costly assumption that integer-frame agreement proves every interpolation path.

## Evidence and related work

- [Final experiment](Artifacts/experiment.json) · [Fresh-process checks](Artifacts/verification.json) · [Preview scope](Artifacts/package.json)
- [Planted rig](Artifacts/planted.blend) · [Following control](Artifacts/following.blend) · [Original preview](Artifacts/planted-preview.mp4)
- [Comparison one](Artifacts/comparison-1.jpg) · [Comparison two](Artifacts/comparison-2.jpg)
- [Constraint baking without changing the pose](../../Development%20Studies/Animation%20and%20rigging/Constraint%20baking%20without%20changing%20the%20pose.md)
- [Reducing animation keys by contact error](../../Development%20Studies/Animation%20and%20rigging/Reducing%20animation%20keys%20by%20contact%20error.md)
- [A useful animation control must fail for the intended reason](A%20useful%20animation%20control%20must%20fail%20for%20the%20intended%20reason.md)
- [Support and contact index](INDEX.md)

## Executed density follow-up

[More animation keys can amplify a rotation discontinuity](../Dense%20motion%20bake%20lab/More%20animation%20keys%20can%20amplify%20a%20rotation%20discontinuity.md) extends this question with saved raw and corrected artifacts, finite-grid probes and explicitly retained failed expectations.
