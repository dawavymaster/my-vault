---
title: "UV and surface scale acceptance"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, uv, materials]
status: research-and-original-guidance
implementation_tested: false
---

# UV and surface scale acceptance

## Evidence and limits

The retrieved official [Blender UV Editing article excerpt](https://docs.blender.org/manual/en/4.0/modeling/meshes/uv/editing.html) distinguishes Average Island Scale from Minimize Stretch. The [UV Overlays excerpt](https://docs.blender.org/manual/en/latest/editors/uv/overlays.html) distinguishes angular distortion from area distortion. Search exposed these relevant body sections, but direct page retrieval failed; no installed Blender version or UI was checked. The following acceptance workflow is original guidance, not a completed UV audit.

## Separate three problems

An asset can have low angular distortion yet inconsistent texture density. It can have uniform density yet waste space on surfaces that never appear. It can have a compact atlas yet produce visible seams under moving light. Therefore “unwrapped successfully” is insufficient. Review shape preservation, density allocation and seam behavior separately.

Before unwrapping, freeze the intended scale and identify important views. A hero's face emblem may deserve more space than the hidden back of a belt, but that is an intentional exception, not a universal requirement to make every island the same size. Document each exception. If later shots reveal a previously hidden surface, revisit its allocation rather than blaming the texture artist for the old assumptions.

## Production procedure

First apply a checker whose cells contain orientation marks. A plain checker shows compression; labeled cells also reveal rotation and mirroring. Inspect the actual deformed or articulated pose used in the shot. For R6 accessories, rigid motion still exposes seams and previously hidden faces even without soft deformation. Inspect the model in shaded and unlit views so lighting does not hide discontinuities.

Second compare neighboring surfaces of the same material family. A cloth weave or metal grain should maintain an intentional scale relationship. Record where a seam is permitted and where continuity is required. Mirroring is acceptable only if asymmetry, lettering, wear direction and baking requirements permit it. An efficiently mirrored symbol that reads backward is a failed asset.

Third test atlas boundaries at reduced viewing size. Evaluate whether padding and filtering allow colors from neighboring islands to leak into exposed edges. This is a visual test, not a promise that a particular padding count is sufficient for every texture and engine. Change the layout or edge treatment based on the observed failure.

Finally inspect the export material assignments. Confirm that each map accompanies the correct material and that names remain understandable. A beautiful source scene whose exported gloves use the boot material is not a finished asset. Preserve a small manifest connecting object, material, texture purpose and intended color treatment. Do not infer success from the fact that an export file exists.

## Worked SMASH example

An armored forearm has a large red panel, dark joint region and a small white insignia. The first atlas places all faces at equal density, leaving the insignia blurred during a cinematic wrist close-up. Instead of increasing the entire atlas, compare the actual screen size of the insignia and reallocate a justified area. Keep neighboring red panels at a consistent pattern scale. Then inspect the underside at the repulsor pose; if the camera sees a formerly hidden seam, repair that seam locally.

The same asset is reviewed in a distant combat shot. A sharp tiny insignia may now flicker or disappear, which is not necessarily failure: it may appropriately become unreadable. Failure occurs if its aliasing produces a distracting flashing patch, or if the main red/dark material split becomes muddy. The close-up and distant view have distinct success conditions.

## Failure modes and acceptance

Watch for a stretched checker concealed by grime, perfect packing that destroys directional patterns, texture resolution used to compensate for poorly allocated UV area, and incompatible maps assigned by filename guesswork. Another common failure is treating all islands as independent when a continuous painted stripe crosses them.

Acceptance includes readable orientation markers, justified density differences, stable visible seams, no reversed required symbols, and export-side checks. Save the checker render alongside the final material render; this makes future edits diagnosable. A final note should identify which camera, pose and export were inspected. Do not claim universal correctness from a single viewport.

## Claude prompt

“Review UV shape, density and seam behavior independently. Show labeled-checker evidence at the intended close and gameplay views. Explain every major density exception. Fix reversed symbols and visible seam contamination before increasing resolution, then verify the exported material-to-object mapping.”

Related: [Material classes](03%20Material%20proximity%20classes.md), [Reference-fit cameras](01%20Reference-fit%20cameras%20before%20geometry.md), [Authoring handoff](13%20Artist-to-engine%20motion%20handoff.md), [Index](INDEX.md).
