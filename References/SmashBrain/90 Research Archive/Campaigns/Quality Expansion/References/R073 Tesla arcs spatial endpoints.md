---
title: "R073 — Tesla arcs spatial endpoints"
tags: [research, visual-reference, vfx, modeling, quality-expansion]
date: 2026-10-14
---

# R073 — Tesla arcs spatial endpoints

Related: [Reference index](../Reference%20index.md)

[Original creator source](https://www.youtube.com/watch?v=oBqzuaRvDJg) · [Saved video](../../../../03%20VFX/References/vfx-reference-hunt-20261014/videos/oBqzuaRvDJg.mp4) · [Reviewed samples](../../../../03%20VFX/References/vfx-reference-hunt-20261014/studies/oBqzuaRvDJg_contact_sheet.jpg)

## Evidence and review limits

Creator: Orson Favrel. Saved source-frame resolution: 720 × 415 pixels. Inspected samples at 0.26s, 0.78s, 1.31s, 1.83s, 2.35s, 2.87s, 3.40s, 3.92s, 4.44s, 4.96s, 5.49s, 6.01s, 6.53s, 7.05s, 7.58s, 8.10s. Sampled visual review only; no claim of continuous playback, complete tutorial review, audio analysis, or gameplay/performance testing. Technical implementation is unverified unless explicitly attributed to a creator explanation.

## Original visual analysis and application

The Tesla arc breakdown samples show bright angular line groups around a dark central sphere-like region, with a broad warm halo in the background. The enlarged sample exposes the path shapes clearly: short connected segments form partial loops and protrusions rather than one smooth continuous circle. This is useful evidence for studying structure before final material polish. The clip does not reveal a complete algorithm, but it makes the endpoint and path problem visible. Electrical-looking marks need to appear related to a source, destination, or enclosing surface rather than scattered arbitrarily in space.

An original arc system can be designed as a graph. The graph has anchor points and paths connecting selected pairs. That description is mathematical, not a statement about the creator's implementation. First choose what the anchors represent: points on a sphere, contacts on a weapon, two hands, or a target surface. Then decide which connections are allowed. Without that rule, random lines may cross the center or extend in directions that contradict the intended material. The visible result should suggest a coherent field even if the individual paths change rapidly.

For a spherical arrangement, distinguish paths that lie near the surface from paths that leap away from it. Surface-following paths reinforce the sphere's form. Outward arcs make the energy feel less contained. A mixture can be effective when one behavior dominates. An original prototype can define a sphere center and radius, place candidate anchors around it, and use a small number of outward deviations. The key visual test is whether the sphere remains the organizing shape. If the arcs become a large unrelated tangle, the central object loses its role.

Path irregularity should have several scales. A large bend establishes the route, while smaller deviations make it feel unstable. Applying the same random displacement to every point can create a uniformly noisy line with no hierarchy. Instead, design a clear main path and add restrained local variation. Preserve stable endpoints so the arc appears attached even while its middle changes. This approach can be tested with simple lines before any glow. If the structure looks unconvincing without a halo, brightness may only conceal the weakness rather than solve it.

The distinction between replacing a path and deforming a path affects perceived continuity. Replacing every segment at once can create a strobing, discontinuous result. Gradually changing every segment can make the electricity feel like a soft rope. Neither is always wrong, but the desired material should guide the choice. A proposed study can compare brief discrete path changes with smaller continuous variations between them. Keep the same anchor points and overall scale. Judge whether the result feels energetic while remaining attached, rather than assuming that maximum randomness produces maximum realism.

Line width and brightness need separate control. A thick pale path can dominate the frame even without much glow. A thin path with a broad halo can appear energetic while retaining a delicate core. The breakdown's simplified bright lines are useful for structural inspection, but they should not automatically become the final material target. In a future effect, compare the core silhouette and the surrounding light separately. Make sure the halo does not merge neighboring paths into a solid blob. The spaces between arcs are part of the design because they reveal the underlying object.

Modeling may be unnecessary for some path structures and useful for others. Native beams or trails can express certain connections, while authored geometry may be appropriate when a stable sculpted silhouette is required. A scripted path approximation should not be described as arbitrary shader support or particle collision. Its capabilities depend on the actual chosen implementation. For a Roblox prototype, begin with a small number of paths and measure the cost of updating them before increasing density. Do not infer a performance budget from an editor demonstration or from the number of visible lines in a compressed video.

Coordinate handling deserves a deliberate test because it can produce visually confusing failures. A path authored around an object's local center should remain attached when that object translates or rotates. If some points are treated as world-space and others as local-space, the arcs may stretch or drift. Test a stationary object, a translating object, and a rotating object with the same effect. Use diagnostic colors for anchors and intermediate points. This is an original QA exercise, not evidence that the source uses any particular coordinate system or has such a bug.

The most informative artistic test removes the central sphere temporarily. The arcs should still imply its presence through their distribution, but not become a perfectly uniform wireframe. Then restore the sphere and inspect which paths cross in front of or behind it. Occlusion should reinforce depth. If every line appears equally visible through the object, the result may read as a flat overlay. That can be a deliberate graphic style, but it should not be confused with a spatial electrical field. Choose the presentation according to the hero and the camera.

This study should be paired with a finished-material reference, because structural clarity and final appearance solve different problems. The breakdown helps evaluate path organization, anchor logic, and the balance of loops and protrusions. A finished sphere helps evaluate surface values, halo, and environmental contrast. Keeping those reviews separate prevents material polish from hiding a weak path system. For future authorized work, preserve the smallest convincing number of arcs, document which endpoints are stable, and test the effect on the actual moving object. The knowledge-base analysis does not establish a ready-made Roblox implementation or authorize changes to current abilities.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Beam endpoints and power paths](../../../../14%20Studio%20Production/Knowledge/Concepts/Beam%20endpoints%20and%20power%20paths.md)
- [Temporary objects and interruption cleanup](../../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)

Compare the evidence with:

- [Lightning anchors versus electrical fields](../../../../14%20Studio%20Production/Knowledge/Comparisons/Lightning%20anchors%20versus%20electrical%20fields.md) — Compare directed energy between anchors with arcs organized around a field.
- [R058 Lightning beam anchors](R058%20Lightning%20beam%20anchors.md) — Compare directed energy between anchors with arcs organized around a field.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
