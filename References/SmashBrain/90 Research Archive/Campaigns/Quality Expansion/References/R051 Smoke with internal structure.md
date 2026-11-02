---
title: "R051 — Smoke with internal structure"
tags: [research, visual-reference, vfx, modeling, quality-expansion]
date: 2026-10-14
---

# R051 — Smoke with internal structure

Related: [Reference index](../Reference%20index.md)

[Original creator source](https://realtimevfx.com/t/stylized-smoke-texture-substance-designer-breakdown/30038) · [Original GIF](../../../../03%20VFX/References/vfx-reference-hunt-20261014/nonmesh_studies/marina_smoke.gif) · [Reviewed samples](../../../../03%20VFX/References/vfx-reference-hunt-20261014/nonmesh_studies/marina_smoke_sheet.jpg)

## Evidence and review limits

Creator: Marina VFX. Source image resolution: 256 × 256 pixels. Inspected GIF samples at 0.000s, 0.400s, 0.800s, 1.200s, 1.550s, 1.950s, 2.350s, 2.750s. Sampled visual review only; not continuous playback, audio review, or a gameplay/performance test. Creator article explanations and original proposed adaptations are distinguished in the analysis.

## Original visual analysis and application

The useful distinction in this reference is between a smoke shape and a smoke texture. A shape establishes where the mass exists, which side is heavier, and where the viewer should look. Texture subdivides that mass. If the silhouette is weak, adding more wisps simply creates a complicated weak shape. In the sampled images, four puffs offer different internal arrangements rather than one perfectly repeated cloud. That suggests a productive design question: can several elements share one material identity while remaining distinct enough that repetition does not reveal the construction?

For an original effect, begin with a few broad grayscale masses and postpone fine noise. A puff intended to rise behind a fighter needs a stronger vertical tendency than smoke spreading along the floor. A puff intended to burst sideways needs an asymmetrical leading side. Those are composition decisions before they become software decisions. Draw each candidate as a small black silhouette. If every candidate becomes an interchangeable circle at that size, the set does not yet contain useful variation. Change the major lobes, balance of occupied space, and direction of the taper before adjusting fine edge detail.

Internal value design can suggest thickness without reconstructing a real volume. A broad bright area reads differently from several narrow bright ridges. The broad area can imply a dense body receiving light; the ridges can imply thinner edges or curled folds. Neither interpretation should be accepted automatically. Test it against the intended environment. On a pale sand map, a soft pale puff may almost disappear, while a dark central pocket maintains structure. At night, an excessively bright outline can make ordinary smoke read as magic. The desired material determines whether that conversion is appropriate.

Negative space deserves the same attention as the visible smoke. Holes and breaks create apparent depth because the viewer can see one layer through another. However, evenly distributed holes can make the material resemble foam, lace, or damaged fabric. Concentrating gaps near the outer boundary creates a different impression from puncturing the center. For a heavy impact cloud, keep a coherent central mass and let fragments separate at its edges. For supernatural vapor, allow larger interior gaps and longer unsupported curls. These are artistic proposals; the sample does not demonstrate a physically simulated smoke volume.

The four-image arrangement is especially valuable as a warning about atlas assumptions. Several images packed into a grid are not necessarily sequential moments of one animation. Treating unrelated variants as consecutive frames can make a cloud jump between incompatible silhouettes. Before using an atlas, label whether each cell is a time sample, a random variant, or a material component. This small metadata decision determines the playback strategy. A chronological sequence needs continuity of mass and position. A variant set needs consistent framing and believable distribution across separate particles. Both can be useful, but they solve different problems.

An original Roblox exercise should compare three versions of the same small impact cloud. In the first, use one well-designed puff. In the second, use several variants with restrained rotation and size differences. In the third, keep the second version but add an independently timed edge layer. Hold the camera, lighting, scale, and total scene composition constant. The purpose is to identify which added layer improves depth rather than merely increasing visible complexity. Record whether the cloud reads when the fighter is moving across it, because a static empty stage can conceal poor contrast against an actual character.

Contact with the environment is another separate design problem. A cloud floating above the floor may look disconnected even when its texture is attractive. A low, broad foundation can provide an apparent contact region, while higher puffs imply rising material. Avoid making that foundation a perfectly opaque disk unless the intended effect actually contains a solid mark. On steps or sloped surfaces, a single horizontal layer may betray the illusion. For a future authorized implementation, compare a small set of surface-oriented emitters with a less literal airborne treatment. Choose according to the camera and terrain rather than assuming one solution works everywhere.

Temporal design should preserve the distinction between displacement and dissipation. Moving a puff farther away is not the same as making its body break up. Scaling it uniformly is not the same as having its edges disperse. A convincing stylized result can combine all three, but their order matters. One proposed sequence is a decisive outward expansion, a short interval of slower drift, and a final reduction of opacity and visible edge structure. This is a study design, not a measured description of the tutorial. Sparse sampled frames cannot establish the exact easing or timing used by the creator.

Production quality depends on what remains readable after reduction. Inspect the texture at the approximate projected size it will occupy during combat, not only while it fills an image editor. Thin ridges can collapse into noise; subtle pockets can vanish; neighboring particles can merge into one pale slab. Reduce the number of simultaneous layers before compensating with contrast. A texture that works with two instances may be more useful than a more intricate texture that requires ten. Actual performance must be measured in the target scene, but visual economy can be evaluated before any profiler is involved.

The final study should include a small comparison sheet with identical backgrounds, camera distance, and color treatment. Mark the version with the clearest major mass, the least obvious repetition, and the cleanest disappearance. Then explain the decision in visual terms rather than calling one option more realistic. For SMASH Universe, this research supports selective non-mesh and hybrid experiments without changing the approved effects automatically. Figma can supply controlled masks and graphic textures where suitable; Blender remains useful when a visible solid or curved silhouette genuinely needs geometry. The lesson is to choose a representation that preserves the intended material and action, not to declare one representation universally superior.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Choosing sprites beams trails or meshes](../../../../14%20Studio%20Production/Knowledge/Concepts/Choosing%20sprites%20beams%20trails%20or%20meshes.md)
- [Screen occupancy and combat readability](../../../../14%20Studio%20Production/Knowledge/Concepts/Screen%20occupancy%20and%20combat%20readability.md)

Compare the evidence with:

- [Smoke mass versus smoke breakup](../../../../14%20Studio%20Production/Knowledge/Comparisons/Smoke%20mass%20versus%20smoke%20breakup.md) — Compare coherent smoke mass with erosion and fragment separation.
- [R055 Stylized smoke breakup](R055%20Stylized%20smoke%20breakup.md) — Compare coherent smoke mass with erosion and fragment separation.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
