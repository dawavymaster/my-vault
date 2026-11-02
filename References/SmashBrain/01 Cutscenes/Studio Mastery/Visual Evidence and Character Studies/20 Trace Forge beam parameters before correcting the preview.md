---
title: Trace Forge beam parameters before correcting the preview
tags: [Forge, VFX, source-study, beam, diagnosis]
date: 2026-10-25
---
# Trace Forge beam parameters before correcting the preview

## Exact source scope

The public Forge repository's HEAD resolved on 25 October 2026 to `f3faf4f42ce4e87d9748c3ac4763e2cc039a0512`. The beam, particle and Bezier effect files were read through the GitHub connector. They were not installed or executed. The [beam file](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/effects/beam.luau) has blob identity `aef16f6adbd428d67489d82c14880a904fea80ac`. The existing [installed-runtime record](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md) describes a different local module; its historical inspection is not a fresh live check.

Within this public beam function, endpoint length scaling is handled separately from texture length. A varying length-scale range invokes an interpolated geometry update. The constant branch is gated by the texture-length start value rather than the constant geometric length-scale value. The helper also calculates its endpoint offset from attachment-local positions. These are static observations about this function, not confirmation of a visible defect in the complete pipeline or the owner's installed plugin.

## Original diagnosis: follow one parameter end to end

A misleading preview often causes an artist to compensate in the wrong place. If a beam appears too short, increasing texture length may change the repeated image without solving its geometry. If an endpoint moves unexpectedly, changing a camera-facing setting may hide the symptom from one angle while leaving the world-space relation wrong. Start by naming the quantity that failed: endpoint distance, apparent width, texture repetition, curvature, orientation or lifetime.

Create a small declared parameter packet before any implementation test. Record the reference beam, both attachments, their parents, local and world transforms, geometry-length inputs, texture-length inputs, duration and the exact runtime version. Keep one dimension variable at a time. This prevents a multi-property preset from obscuring which value actually controls the observed difference.

The constant-branch observation suggests a specific unexecuted test. Compare a beam with equal start/end geometry scales against one with a very small scale variation, while holding texture length fixed. Then change only the texture-length input. If the constant and almost-constant cases behave unexpectedly differently, trace the initialization and dispatch path before patching anything. Upstream cloning, normalized attachments or prior transforms could affect the result. This note does not assume those paths are absent.

## Attachment spaces need explicit witnesses

A local position is meaningful relative to its own parent. Subtracting two local positions is an understandable distance only when they are expressed in a common coordinate system. An original test should therefore include attachments under a common parent and attachments under different transformed parents. Record the intended world-space endpoints, not only the numeric local values shown in the editor.

Use an asymmetric arrangement so a mistaken rotation or mirrored endpoint cannot accidentally look correct. A perfectly centered straight beam can conceal a transform error that becomes obvious when the actor turns. Repeat the same visual check after translating and rotating the parent. If the source effect is meant to remain at a world impact point, include a moving actor after release so unwanted following becomes visible.

These proposed fixtures are diagnostic questions, not a new integration script. Do not require or initialize the live module merely to inspect its exports. Do not automatically replace the owner's copy with public HEAD. The task may need a small adapter, an authoring correction or a version-specific workaround, but the correct choice depends on actual reproduction and the current project's ownership rules.

## Preserve the artistic target while investigating

Keep the intended reference frame beside the parameter packet. A technically consistent beam can still fail because its visual job is unclear. Ask whether it connects two actors, announces a route, outlines a shape or leaves a motion history. That purpose determines which endpoint should move and what should happen when the source actor recovers. The [ghosty study](18%20Forge%20gallery%20ghosty%20-%20track%20the%20hand%20through%20the%20release.md) offers a source/route/aftermath exercise without claiming how the original was constructed.

When a candidate changes, compare both the numerical relation and the resulting image. A corrected endpoint distance should not silently reverse a texture's direction or leave an unintended residual. Conversely, a visually pleasing workaround should not be accepted if it depends on one camera or one world orientation that the actual game cannot guarantee. Record the tradeoff instead of calling every apparent fix final.

## Claude execution brief

Identify the failing visible quantity and inspect the exact local runtime contract. Treat this pinned public source as a research lead. Prepare common-parent and transformed-parent endpoint fixtures, plus constant and varying geometry-length cases with texture inputs controlled independently. Execute only in an authorized isolated environment. Preserve the prior source and record every changed parameter. Report whether the complete pipeline reproduces the static concern, whether the proposed correction preserves the artistic target, and which cases remain untested.

The appropriate conclusion today is a better test plan grounded in a real source branch. It is not that Forge is broken, that the installed version matches public HEAD, or that a static code review has repaired the owner's effects. A precise unanswered question is more useful than an arbitrary ninety-degree rotation or a guessed property change presented as expertise.

Related: [Visual index](INDEX.md), [Forge compatibility](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md), [Forge playbook](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md), [Engineering](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/INDEX.md), [Source review receipt](session004-forge-source-review.json)
