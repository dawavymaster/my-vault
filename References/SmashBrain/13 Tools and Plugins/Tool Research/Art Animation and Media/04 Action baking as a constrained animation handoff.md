---
title: "Action baking as a constrained animation handoff"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Action baking as a constrained animation handoff

Related: [Art animation and media index](INDEX.md) · [Rigify only where a control rig earns its complexity](08%20Rigify%20only%20where%20a%20control%20rig%20earns%20its%20complexity.md) · [Eclipse Blender bridge with explicit direction and outputs](14%20Eclipse%20Blender%20bridge%20with%20explicit%20direction%20and%20outputs.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender builtin operator |
| Version | Installed4.4.3 RNA reference for bpy.ops.nla.bake read |
| Blender 4.4.3 | Operator metadata verified in existing installed snapshot; call and poll not tested |
| License | Blender GPL family |
| Cost | No additional software purchase |
| Maintenance | Version-specific operator properties; inspect installed API before use |
| Recommendation | Use only when a transfer requires sampling |

The local installed-API reference describes baking selected objects' transforms to an action and exposes frame range, step and visual-keying controls. That is a conversion capability, not an animation-quality improvement. Baking a twitchy performance preserves the twitch unless an artist deliberately revises the motion first.

For an Eclipse handoff, identify the output skeleton rather than every control bone. The source rig may use constraints to make posing easier; the destination needs the intended resulting transforms. Keep a source action, an export action and an explicit mapping sheet. Avoid generating keys over an entire forty-second sequence before testing one planted foot, a torso turn and a prop attachment in a short witness.

Adoption plan: use the existing Blender operator in a disposable scene copy. Read the installed settings and selection state, then write the proposed call and affected objects into a review log. Do not clear constraints or overwrite the only action as a convenience. Check frame-rate agreement with Eclipse and avoid interpreting integer frame numbers as seconds. Retain any intentional held accents in the evaluation criteria.

Acceptance experiment: sample a one-second rigid R6-compatible output action containing a held contact, a fast shoulder rotation and a root translation. Compare world transforms before and after baking at keyed and intermediate times. Review a normal-speed preview and a contact close-up. Fail if the foot drifts, the torso flips, a prop detaches, or a timing hold changes. Record numeric tolerances before the comparison rather than selecting them after seeing a failure.

Do not add elbow or knee deformation to solve R6 limitations. Adjust the torso, shoulder, hip, root and camera deliberately. Dense sampled curves may be necessary for faithful transfer, but they are less pleasant to edit; the editable master should remain clear. No bake, action modification or bridge transfer was performed here.

## Primary evidence

- [Installed Blender 4.4.3 bake operator reference](https://docs.blender.org/api/4.4/bpy.ops.nla.html#bpy.ops.nla.bake)
