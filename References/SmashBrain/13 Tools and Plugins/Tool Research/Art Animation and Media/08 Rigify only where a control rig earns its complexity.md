---
title: "Rigify only where a control rig earns its complexity"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Rigify only where a control rig earns its complexity

Related: [Art animation and media index](INDEX.md) · [Action baking as a constrained animation handoff](04%20Action%20baking%20as%20a%20constrained%20animation%20handoff.md) · [Eclipse Blender bridge with explicit direction and outputs](14%20Eclipse%20Blender%20bridge%20with%20explicit%20direction%20and%20outputs.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender bundled rigging addon |
| Version | Installed Rigify 0.6.10; declared minimum Blender 4.0 |
| Blender 4.4.3 | Installed file directly read; enabled status and rig generation unverified |
| License | GPL 2-or-later in installed source header |
| Cost | Bundled; no additional purchase |
| Maintenance | Official bundled component; version follows installed Blender |
| Recommendation | Conditional; not default for R6 |

Rigify builds rigs from component systems. The installed 4.4 source confirms Rigify 0.6.10 is present, but presence is not the same as enabled state or successful generation. For this project it is an optional authoring aid for an appropriate physical model, not permission to replace Eclipse or turn an R6 actor into a deforming humanoid.

Ask what the control rig must accomplish. If a rigid arm needs three clear poses, adding a full human rig introduces mapping work without necessarily improving acting. More complex props, creatures or offline presentation models may justify additional controls. Keep the deformation/output layer separate from animator-facing controls and document exactly which outputs may leave Blender.

Adoption plan: inspect the bundled addon before considering any external rig package. Generate only in a disposable scene using an intentionally simple test model. Name controls and outputs distinctly, record rest pose and scale, and retain the original model. Do not build the final shot around a rig until the output can be evaluated independently of its controls.

Acceptance experiment: produce a short movement with a constrained contact and a rotating attached object. Compare the output transforms after baking with the source rig's evaluated motion. Then test the intended handoff independently. A visually impressive control interface fails if export loses a constraint, alters the rest pose or introduces a new joint the destination does not have.

For R6, insist on rigid limb segments and use torso, shoulders, hips, root motion and carefully directed staging to express force. A tool cannot choose good anticipation or resolve an implausible center of mass by itself. If Claude recommends Rigify, its plan must identify the specific benefit, the required mapping and the rollback path. No controls were generated or existing character rigs modified here.

## Primary evidence

- [Blender Rigify documentation](https://docs.blender.org/manual/en/4.1/addons/rigging/rigify/index.html)
