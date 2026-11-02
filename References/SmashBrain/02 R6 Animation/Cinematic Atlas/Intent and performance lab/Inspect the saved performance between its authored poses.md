---
title: "Inspect the saved performance between its authored poses"
tags: [research, cinematography, animation, ai, production]
date: 2026-10-16
evidence: original-experiment-and-production-guidance
implementation_tested: offline-only
---

# Inspect the saved performance between its authored poses

A new process reopened all four saved performance scenes without running the authoring pose function. It tested 96 integer frames and 285 quarter-frame positions per scene. The independent checker derived rod endpoints from object transforms, foot soles from geometry and the hand gap from the prop plane. This is a stronger artifact check than rereading the intended target values, because it examines what the saved animation actually evaluates to.

Twenty-five of twenty-nine checks pass. Fixed segment lengths, planted foot centers, sole heights, front-plane bounds and the prescribed contact or abort behavior remain within their declared checks. The largest recorded integer reference discrepancy is about 0.00000126 scene unit. However, each scene fails the 0.00001 subframe rod-join bound. A and A2 reach about 0.01221 gap at frame 80.5, B about 0.01660 at 14.5, and C about 0.00873 at 21.5. All four failures are retained in the report.

A targeted follow-up renders the saved proxies and a freshly evaluated analytical pose at those three known times. The directly evaluated joins are below 0.000001 in each case; the saved gaps reproduce. This separates the analytic pose relation from the independently interpolated representation of its parts. The result is not an accusation that the original hand targets were wrong. It shows that independently animated segment transforms need their own between-key acceptance criteria.

Projected through the same 640 by 360 camera, the saved endpoint separations are about 0.751,1.007 and0.538 pixels respectively. These numbers describe projected geometric points, not a rendered color difference or a viewer detection threshold. In the native comparison sheet, the overall poses look very similar and the rounded joint geometry partly masks the discrepancy. The lack of a dramatic visible crack does not make the geometric result zero, while a failed tiny bound does not by itself prove that an audience will notice the defect.

The correct handoff is therefore mixed. The stills support discussion of hand reversal, attention direction and contact timing. The saved scenes also contain a measured interpolation limitation and are not approved as production exports. The geometric tolerance is an experimental choice in unmapped scene units. It should not be relabeled as a universal Roblox quality standard, nor loosened silently just to make every checkbox green.

Potential next repairs include evaluating a connected rig at playback time, deriving all rendered segment transforms from shared evaluated joints, or baking a continuity-aware representation more densely and rechecking the known times. None of those repairs was executed in this session. The preceding density study supplies relevant evidence about why increased key count alone can fail. A future revision should preserve this artifact as a regression case and compare the new representation at both broad and targeted schedules.

The acting and geometric questions remain separate. A2's greater withdrawal is visible in the inspected stills, but its unchanged late-return join failure shows that clearer intention does not automatically improve interpolation. Likewise, a perfect join would not solve the fixed crouch or hidden far arm. A useful AI animation assistant must report both kinds of weakness and choose the next repair according to the production goal.

## Evidence

[Original experiment](Artifacts/experiment.json) · [Controlled hesitation revision](Artifacts/revision.json) · [Reproduction files](Artifacts/README.md)

## Related production notes

[Contact validity does not prove an interaction performance](Contact%20validity%20does%20not%20prove%20an%20interaction%20performance.md) · [More animation keys can amplify a rotation discontinuity](../Dense%20motion%20bake%20lab/More%20animation%20keys%20can%20amplify%20a%20rotation%20discontinuity.md) · [Lab index](INDEX.md)
