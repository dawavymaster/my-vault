---
title: "Constraint baking without changing the pose"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Constraint baking without changing the pose

Blender's Bake Action can record evaluated transforms with Visual Keying, including the result of constraints. [Documented capability](https://docs.blender.org/manual/pt/5.3/editors/nla/editing/strip.html).

The SMASH production problem is that a convincing Blender pose can depend on controls the game never receives. Treat the editable rig and the export skeleton as different deliverables. Preserve the authored action, duplicate the export target, and bake only the channels the receiving pipeline understands. Write down the sampled interval and which constraints were disabled after baking. A pose comparison is meaningful only when both copies are evaluated at identical times with the same root placement.

Check more than the silhouette. Track the supporting foot, striking fist, head and carried prop. A tiny shoulder difference can create a large hand error at full extension. A static first frame may match even when the elbow diverges midway through a swing. Likewise, baking only selected bones can leave an apparently correct torso while omitting an essential attachment bone.

For a future authorized validation, overlay the constrained and baked versions in contrasting colors at anticipation, contact and recovery. Then disable the authoring controls entirely and replay the baked copy. Export and reimport that copy into a clean review scene; compare the same contact measurements again. Record separate failures for bake mismatch and import mismatch, so an exporter problem is not hidden by editing the source animation to compensate.

Related: [Discipline index](INDEX.md) · [A contact ledger for changing support](A%20contact%20ledger%20for%20changing%20support.md) · [Reducing animation keys by contact error](Reducing%20animation%20keys%20by%20contact%20error.md) · [A minimal animation round-trip witness scene](A%20minimal%20animation%20round-trip%20witness%20scene.md)

## Sources and evidence scope

- [Blender Manual - Bake Action](https://docs.blender.org/manual/pt/5.3/editors/nla/editing/strip.html)
