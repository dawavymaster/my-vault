---
title: Smooth sculpted forms — retopology and export
tags: [research, modeling, blender, retopology, materials, export, quality]
date: 2026-10-14
---

# Smooth sculpted forms — retopology and export

Related: [Model and map QA playbook](Model%20and%20map%20QA%20playbook.md) · [Existing modeling quality guide](../../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/VFX%20and%20modeling%20quality.md) · [Owner preferences](../../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

This is an original production study for future authorized work, supported by the technical documentation cited beside individual facts. No model was created, imported, or tested during this writing pass. Current Blender documentation sometimes describes versions newer than the project's Blender 4.4; the underlying distinctions below are useful, but interface names, defaults, and export options must be checked in that installed version. New research media is limited to tutorials and references, so this study does not authorize collecting raw models or texture packs.

## Resolve the art contract before smoothing anything

The owner wants rounded, sculpted organic forms and curved environment props without visible triangle facets. This includes foliage, jars, pottery, fabrics, rocks, dunes, coins, jewelry, and similar forms. That direction is more demanding than a global shading command: the outside contour, the transition between volumes, and the illuminated surface all have to agree. Architecture may retain deliberately hard edges where the physical object calls for them. A carved stone column should not turn into melted wax because its silhouette was treated like a pillow.

There is an explicit character exception. Doomsday, Hulk, and Beast Boy must retain the approved classic blocky Roblox avatar approach using actual Roblox bodies, clothing, and accessories. The owner rejected rounded full-body Blender muscle shells for those characters. Do not reinterpret an environment-modeling rule as authorization to redesign their anatomy. A smooth ceramic planter beside a blocky fighter can be entirely consistent with this project's direction. The approval question is whether each object follows its own established design contract.

Start a new prop brief with its function, dimensions, closest expected camera distance, likely silhouette, material family, collision role, and whether it moves or deforms. A small pot seen from the combat camera has different demands from the same pot held against the lens during a cinematic. Record both uses if the asset must serve both. Otherwise, a team may overbuild an inconspicuous object while leaving a close-up silhouette visibly polygonal. Decide where attention will land before deciding where geometry will go.

## Separate contour, surface normals, and surface detail

Blender's smooth shading adjusts how normals are interpolated across faces. It changes the appearance of surface lighting, while subdivision changes the geometry itself. These are separate operations. A low-sided cylinder can acquire a smooth highlight while keeping a visibly angular rim. [Blender shading documentation](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/face/shading.html?highlight=smooth+shading), [Subdivision Surface documentation](https://docs.blender.org/manual/id/dev/modeling/modifiers/generate/subdivision_surface.html).

Use three diagnostic views for the original shape study. First, render or inspect a flat silhouette against a contrasting background; this isolates contour quality. Second, use a neutral material and a broad side light; this exposes waviness, pinching, and unexpected normal transitions. Third, restore the intended materials and scene lighting; this reveals whether roughness or texture noise is hiding a geometry problem. A model should not need darkness, bloom, or a busy texture to conceal an angular outline.

The owner's 24-or-more segment starting point for jars and cylinders is a useful baseline, not proof of roundness at every scale. For an ideal regular polygon approximating a circle, the maximum radial gap at an edge midpoint is `r × (1 − cos(π/n))`, where `r` is the projected circle radius and `n` is the side count. At an 80-pixel radius, 24 sides produce roughly 0.68 pixels of this idealized error; at a 400-pixel radius, the same construction produces roughly 3.42 pixels. Forty-eight sides reduce that second example to about 0.86 pixels. These are geometric illustrations, not measured project results or a substitute for perspective and antialiasing tests.

The useful conclusion is to allocate segments according to the closest meaningful view and curvature. A very narrow waist may need additional longitudinal rings to preserve its profile even when the circular cross section has enough sides. A broad flat wall needs very little internal geometry unless it deforms or carries actual relief. Equal polygon density everywhere is rarely the same thing as equal visual quality.

## Build primary and secondary volumes before ornament

For a sculpted jar, design the base footprint, belly, shoulder, neck, and lip as a coherent profile. Check whether the vessel could stand, whether its opening has believable thickness, and whether its handles join the body through supported forms. Give the shoulder an intentional transition instead of adding random bulges. The object's character should survive when surface decorations disappear. A convincing profile makes later motifs feel attached to a real object rather than pasted onto a primitive.

For a rock, begin with a few broad masses that create a grounded silhouette. Rounded does not mean spherical. An eroded rock may have a heavy lower plane, a sloping upper shoulder, and several softened breaks. The smallest chips should support those larger forms. Random high-frequency noise applied uniformly produces a crumpled surface with no sense of material history. The original exercise is to describe the rock with three masses, then five secondary planes, before introducing any small erosion marks.

For a foliage cluster, design a readable outer rhythm and internal negative spaces. Avoid a stack of obvious low-resolution icospheres. A cluster can be full and soft while still having gaps that communicate overlapping branches. If individual leaves are modeled, their curvature should survive the chosen view; a leaf bent only by shading remains geometrically flat. Use the selected representation deliberately, and do not assume that every leaf must be an independent object. The right unit is the smallest structure that remains visually useful at the intended camera distance.

For cloth, identify what supports it and where gravity pulls it. A hanging banner should have tension near its attachments and longer folds below. A cloth bundle resting on a crate needs compressed folds at contact. Merely adding waves at even intervals does not explain either situation. In a still prop, sculpt those relationships into the model. In an animated prop, decide which folds belong to deforming geometry and which can remain a texture impression. Do not add an untested runtime cloth simulation simply because the asset looks soft.

## Treat remeshing as a construction step

The current Blender manual distinguishes voxel rebuilding, QuadriFlow, and manual retopology. It explicitly warns that automatic remeshing does not generally produce final deformation-friendly topology. Voxel remeshing is useful for rebuilding sculpting geometry, while QuadriFlow serves a different topology-generation role; neither is an automatic animation guarantee. [Blender remeshing and retopology](https://docs.blender.org/manual/en/5.4/modeling/meshes/retopology.html).

Keep the sculpt and the delivery mesh separate. The sculpt stores the desired form; the delivery mesh stores the geometry that will actually be exported. Make an explicit copy before a topology-changing operation. UVs, vertex data, material assignments, weights, and shape information should be checked after such changes rather than assumed preserved. A current manual may list attribute-transfer options that differ from Blender 4.4, which is another reason to inspect the actual result instead of relying on a checkbox name.

Choose retopology according to behavior. A static rock needs convincing silhouette and shading under the intended lighting. A banner that bends needs edges arranged to support those bends. A rotating mechanical hinge needs separate rigid pieces and a correct pivot more than it needs anatomical edge loops. Do not spend hours imposing character-style topology on every brick, and do not use a static-prop decimation strategy for a surface that must fold repeatedly.

Shrinkwrap can help a new mesh follow an existing surface. Its methods include nearest-surface selection and directional projection, with controls that influence the result. This makes it a projection aid, not a tool that knows which side of a thin handle or fold the artist intended. [Blender Shrinkwrap documentation](https://docs.blender.org/UATEST/manual/en/4.5/modeling/modifiers/deform/shrinkwrap.html).

In the proposed retopology exercise, build one loop around the jar lip, another around its widest belly, and a stable base ring. Connect them with enough profile divisions to follow the shoulder. Inspect inside and outside surfaces independently. A point projected onto the wrong nearby surface can collapse a lip or bridge a gap while appearing acceptable from one angle. Rotate the model before accepting the projection, and check that openings have not silently closed.

## Use subdivision and bevels to support a deliberate form

Subdivision is best evaluated as an authored change to the shape, not a finishing filter. Support loops and creases can preserve chosen transitions, but excess support geometry can create pinches or unnecessarily dense areas. Compare the control mesh with the evaluated result. If the rim loses its thickness, the fix may be its construction rather than another subdivision level. Keep a useful editable source even if the exported copy needs evaluated geometry.

Blender's Bevel modifier controls edge treatment with width, segment count, limiting methods, and profile choices. Those controls allow a different treatment for a manufactured edge and a broad rounded transition. [Blender Bevel documentation](https://docs.blender.org/manual/de/5.2/modeling/modifiers/generate/bevel.html).

For this project's architecture, propose small bevels where a hard edge needs to catch light, while preserving the overall planar construction. A wide bevel on every edge can make stone blocks look inflated and metal panels look soft. Compare bevel width to the physical scale of the feature, not just to the object's bounding box. A doorway surround, a decorative coin, and a roof parapet should not share one unexplained world-unit value.

The owner's earlier guidance mentions approximately 35-degree smoothing and FBX face smoothing. Preserve that intention as an art and export contract, while checking Blender 4.4's actual normals workflow. Do not blindly paste an old auto-smooth property into a script for a newer API. The test is whether hard structural breaks remain clean and curved surfaces remain continuous after import, including where separate material regions meet.

## Finish UVs and materials around the final delivery shape

Plan seams where they are least disruptive and where the form naturally changes direction. A jar may hide a long seam at the back, but that does not excuse stretching around the shoulder or tiny UV area on its lip. Use a checker pattern to inspect density and distortion before painting detail. Put more texture area into features that will actually be examined, and keep repeated objects consistent enough that one vase does not appear far blurrier than its neighbors.

Figma remains the requested tool for flat graphic art: signs, motifs, emblems, decorative bands, and carefully prepared color assets. Blender remains responsible for geometry, UV work, and appropriate baking. A Figma color export is not automatically a tangent-space normal map or a physically meaningful roughness map. Keep the purpose of each image explicit. If a decorative band must wrap a pot, design it against the actual UV proportions rather than stretching a finished square illustration until it fits.

Roblox's PBR workflow uses supported texture maps through SurfaceAppearance. Normal detail affects surface appearance without changing the silhouette geometry. Confirm the supported maps and their import arrangement instead of assuming a complex Blender node graph transfers directly. [Roblox PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance), [texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications).

For the original production proposal, use geometry for the pot's rim, handle, and major relief, then reserve baked detail for shallow scratches and subtle surface breakup. Inspect metallic and nonmetallic materials under both neutral and map lighting. A gold trim should read through its material response and controlled highlights, not require a blinding emissive color. Recheck the model without its normal map when diagnosing a problem: a bad bake can resemble a geometry dent, and a geometry dent can be hidden by a noisy bake.

## Export a measured artifact, then verify the imported result

Roblox currently documents a 20,000-triangle limit for an individual general mesh, with separate budgets for avatar asset categories. It also specifies requirements for geometry and skinning. Treat these as import constraints, not a recommendation to spend the maximum on every object. [Roblox general specifications](https://create.roblox.com/docs/art/modeling/specifications).

Create a delivery record with object names, evaluated triangle counts, dimensions, local axes, origin locations, material assignments, texture filenames, and intended collision behavior. The project's truth-file convention exists because import scale and orientation have previously required correction. Preserve the original measured dimensions and compare them with the imported instance. A successful importer dialog does not prove that a doorway is wide enough for a character or that a wheel's pivot sits at its axle.

Roblox's export guide describes FBX settings and distinguishes static exports from exports carrying animation. The Importer exposes scale units, orientation, pivot, and per-object options. These should be reconciled with the project's tested convention through a small known object before batch import. [Roblox export settings](https://create.roblox.com/docs/art/modeling/export-requirements), [Importer documentation](https://create.roblox.com/docs/studio/importer).

The proposed final trial is a three-object set: a jar with a round lip, a stone architectural corner with a controlled bevel, and a soft foliage cluster with deliberate gaps. Inspect them in Blender, then in a separate Studio test place after explicit implementation authorization. Compare matching views at the intended camera distances. Record contour, shading, dimensions, material response, and collision as separate results. If the jar is still angular in silhouette, increase or redistribute actual geometry; do not claim that smooth shading fixed it. If the corner looks melted, restore the structural break. If the foliage becomes a featureless ball, improve the volume design before increasing detail.

The completion evidence should be a concise measured report and a few purposeful comparison views. It should say which checks passed, which camera distances were examined, and which issues remain. This produces a reusable asset standard without confusing a written proposal, a Blender preview, and an actual in-game acceptance test.
