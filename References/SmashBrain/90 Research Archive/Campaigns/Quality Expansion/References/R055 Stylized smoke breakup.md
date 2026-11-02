---
title: "R055 — Stylized smoke breakup"
tags: [research, visual-reference, vfx, modeling, quality-expansion]
date: 2026-10-14
---

# R055 — Stylized smoke breakup

Related: [Reference index](../Reference%20index.md)

[Original creator source](https://realtimevfx.com/t/heres-a-procedurally-generated-stylized-smoke-made-with-unity-vfx-graph-and-shader-graph/18290) · [Original GIF](../../../../03%20VFX/References/vfx-reference-hunt-20261014/nonmesh_studies/gabriel_smoke.gif) · [Reviewed samples](../../../../03%20VFX/References/vfx-reference-hunt-20261014/nonmesh_studies/gabriel_smoke_sheet.jpg)

## Evidence and review limits

Creator: Gabriel Aguiar Prod.. Source image resolution: 652 × 403 pixels. Inspected GIF samples at 0.000s, 0.900s, 1.750s, 2.650s, 3.550s, 4.850s, 6.050s, 6.950s. Sampled visual review only; not continuous playback, audio review, or a gameplay/performance test. Creator article explanations and original proposed adaptations are distinguished in the analysis.

## Original visual analysis and application

The sampled smoke study differs from soft vapor because it uses strongly defined shapes and visible gaps. The result can read almost like animated paper cutouts, yet still suggest smoke through its grouping and direction. That distinction is valuable for stylized superhero effects. A material does not need to reproduce every physical property of smoke to communicate an expanding or dissipating mass. It does need a consistent visual rule. If one part is soft and atmospheric while another is sharply geometric, the relationship should feel intentional rather than like unrelated assets combined without adjustment.

The first design decision is how solid the body should appear. A nearly opaque mass can make an effect feel forceful and graphic, but it can also hide the character. A highly transparent mass preserves visibility but may lose weight. Instead of choosing one transparency value for the entire effect, decide where solidity is useful. The center may establish the primary form while the outer portions break into smaller islands. Alternatively, a hollow shell may imply volume while leaving the actor visible. These are proposed constructions to compare, not confirmed mechanisms inferred from the sampled frames.

Erosion is most convincing when it changes the topology of the visible shape, not merely its overall brightness. A continuous region can thin, develop a gap, and separate into distinct fragments. That sequence gives the eye something to follow. A uniform fade can still be useful, but it communicates disappearance rather than breakup. For an original atlas or mesh-driven study, draw the large shape and its eventual fragments together. Make sure the fragments appear to originate from the parent mass. If they emerge in unrelated locations, the effect may read as a new particle burst rather than the same smoke dissipating.

The shapes should have an internal scale hierarchy. A few large lobes establish the body, medium interruptions create character, and small fragments provide a final edge treatment. If all three scales are equally numerous and equally bright, the result becomes visually noisy. Start with large and medium forms only. Add small details after the effect remains readable at the normal combat camera distance. This also creates an understandable route for simplifying the effect: remove the smallest information first while retaining the body and the strongest gaps. Actual runtime savings depend on the implementation and must be measured separately.

Lighting and material treatment should support the chosen abstraction. A flat white smoke study is useful for judging silhouettes because shading cannot disguise poor shape design. Once color and lighting are introduced, preserve that clarity. Highly glossy highlights can make a smoke mesh resemble plastic. Strong repeated facets can make it resemble a pile of rocks. The source's use of a 3D smoke model is explicit in its chapter metadata, but a mesh alone does not guarantee volumetric appearance. The model, shading, erosion pattern, and camera angle all contribute to whether the viewer reads a soft mass or a solid object.

For Blender preparation, examine the model under simple neutral lighting before applying an elaborate material. Check the silhouette from the expected viewing range and the smoothness of curved transitions. The owner's dislike of visible facets is especially relevant when a rounded mass occupies a large part of the frame. Smooth normals can improve lighting across faces, but they do not change a visibly angular outline. Add geometry where the outline or deformation needs it, and avoid filling hidden interior regions with unnecessary complexity. This is a modeling principle for a future authorized asset, not a request to alter current game models.

An original Roblox adaptation should compare a texture-first puff with a simple mesh-based puff at the same apparent size. Use the same camera path and comparable color values. The texture version may be more efficient to author and may hold a carefully drawn silhouette; the mesh version may preserve spatial relationships across a wider range of views. Neither advantage should be assumed in advance. Rotate around both and look for flattening, silhouette changes, lighting artifacts, and mismatched ground contact. A hybrid can be justified when one representation handles the body and another handles the fine breakup.

Timing must prevent the smoke from feeling like a rigid sculpture being moved upward. Give the major body an understandable evolution: formation, expansion or displacement, and breakup. Secondary fragments should inherit the apparent direction of the parent event even if they diverge later. A puff created by an upward launch should not initially spread in the same way as dust from a horizontal skid. The animation and effect should share a cause. For cinematic work, use the character's motion to establish that cause before the camera moves into a view that emphasizes the smoke's abstract shape.

The most revealing exercise is to remove visual layers in a controlled sequence. First inspect only the silhouette. Then inspect the same effect with its erosion pattern. Then add color, followed by lighting and any secondary particles. At each stage, write down the new information that became available. If a layer does not add material identity, direction, scale, or contact, reconsider its purpose. This avoids treating complexity as proof of quality. It also makes debugging easier because a failure can be traced to the stage that introduced it rather than to the whole effect at once.

The final reference note should remain honest about what was reviewed. Eight sampled GIF frames reveal a family of forms and broad changes, not the full continuity of the tutorial or its runtime cost. The Unity shader workflow should remain a source-specific implementation. For this project, the transferable lesson is the design of clear masses and meaningful gaps, with Blender used where actual geometry is necessary and texture tools used for controlled graphic structure. A future test should preserve the approved game style, keep the actor visible, and evaluate the effect in gameplay before declaring it production-ready.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Choosing sprites beams trails or meshes](../../../../14%20Studio%20Production/Knowledge/Concepts/Choosing%20sprites%20beams%20trails%20or%20meshes.md)
- [Silhouette detail and viewing distance](../../../../14%20Studio%20Production/Knowledge/Concepts/Silhouette%20detail%20and%20viewing%20distance.md)

Compare the evidence with:

- [Smoke mass versus smoke breakup](../../../../14%20Studio%20Production/Knowledge/Comparisons/Smoke%20mass%20versus%20smoke%20breakup.md) — Compare coherent smoke mass with erosion and fragment separation.
- [R051 Smoke with internal structure](R051%20Smoke%20with%20internal%20structure.md) — Compare coherent smoke mass with erosion and fragment separation.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
