---
title: Sprite and flipbook authoring for nonmesh effects
date: 2026-10-14
tags: [smash, research, vfx, particles, flipbooks]
review_scope: Primary documentation and creator descriptions inspected. Listed videos are viewing candidates, not watched demonstrations.
---

Related: [VFX modeling and map curriculum](VFX%20modeling%20and%20map%20curriculum%20INDEX.md)

Nonmesh VFX should mean effects that do not require a separately modeled effect mesh. It does not mean the renderer draws no geometry: a particle sprite still needs a surface on which to display its image. This distinction helps choose a practical tool. Dust, sparks, a momentary impact graphic, a small aura accent and a distant energy mote often need a carefully designed image and timing curve more than a complex model. A physical shield boundary or a close camera orbit around a large construct may need actual three-dimensional form.

Roblox describes ParticleEmitter as a source of customizable 2D particles and supports parenting it to a BasePart or Attachment. Its particle guide also warns that appearance varies with graphics quality. That is the relevant platform foundation; Unity and Unreal tutorial node graphs are separate implementations. [Roblox particle guide](https://create.roblox.com/docs/effects/particle-emitters)

## Design the image before increasing the count

For a SMASH hit accent, draw one shape with an obvious center of force. A pointed leading edge can imply penetration or a sharp impact. A rounded expanding mass implies pressure. Thin disconnected flecks suggest fragments. Combining these identities indiscriminately produces a bright cloud whose cause is unclear. Decide which shape carries the event and reserve secondary particles for direction or material response.

Create the first texture in grayscale with a transparent exterior. Examine it against a dark, medium and bright background. A texture that reads only on black will disappear in Metropolis daylight. A bright border around every smoke lobe may resemble electricity rather than dust. Preserve negative space inside the image so the central shape remains visible when several sprites overlap. This is an artistic proposal, not a claim about a particular unviewed tutorial.

Design both the isolated sprite and the group. A convincing single smoke image can become a repetitive flower when emitted with uniform rotation and scale. Test a small family of related silhouettes, limited rotation variation and unequal lifetimes. Avoid solving repetition by adding so many particles that the shape becomes opaque. The viewer should still understand where the impact occurred and which direction the target moved.

## Build a flipbook with a clear life cycle

A flipbook stores a sequence of images in a grid. Treat each frame as a phase in a short animation: a compact beginning, rapid expansion, loss of energy and a clean disappearance. The final frame should lead naturally into transparency rather than abruptly expose a rectangular card. Keep the effect center and intended scale relationship consistent across frames unless movement within the tile is intentional.

Roblox exposes flipbook layout, playback mode, frame rate and frame blending controls on ParticleEmitter. Select these from the current API and texture layout rather than assuming an atlas produced for another engine will animate correctly. Frame blending may help soft smoke, while deliberately stepped graphic accents can lose their crispness if every image is interpolated. [ParticleEmitter API](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)

For an original experiment, draw an eight-frame impact expanding from a narrow wedge into three broken lobes. This frame count is an exercise choice, not a Roblox layout instruction. Arrange the finished artwork in a layout the target emitter supports, documenting any unused cells. Compare a short particle lifetime with a longer one while holding image content constant. The purpose is to discover whether the effect communicates a strike or a lingering hazard, not to find a universally correct duration.

## Use Blender and Figma for distinct jobs

Blender can produce animated source artwork, including graphic shapes and rendered effects. Figma can help organize a texture contact sheet, vector symbols, rings, interface graphics and consistent line weights. It should not be presented as a substitute for sculpting, physically based material authoring or runtime shader support. Raster exports need deliberate transparency, padding and resolution checks. The actual final image matters more than which application produced it.

Pierrick Picaut’s [34-minute Blender VFX video](https://www.youtube.com/watch?v=jJyP5pLJxqk) and [longer character-effects session](https://www.youtube.com/watch?v=JGASKaCDf-Y) are strong viewing candidates for Blender-based source creation. Ben Cloward’s [flipbook lesson](https://www.youtube.com/watch?v=ZWAF_f2aP9s) is a separate engine-specific study of image-sequence presentation. Their public metadata establishes their subjects and durations; the archive does not yet claim to have assessed their motion frame by frame.

## Review the result at combat distance

Use a simple test arena with one moving target, one effect and the actual intended camera distance. Compare three versions: source image alone, main sprite with a few fragments, and the fully layered treatment. If the first version is unreadable, fix the image. If the second is clear and the third obscures the target, remove layers. Check the first and final visible frames for tile boundaries, bright fringes and sudden disappearance. Finish with an oblique view, a bright background and a low graphics setting. Those observations are more useful than a screenshot of an effect against an empty black preview scene.

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Effect phases and primary shapes](../../../../14%20Studio%20Production/Knowledge/Concepts/Effect%20phases%20and%20primary%20shapes.md) — What should the player understand before during and after an effect?
- [Choosing sprites beams trails or meshes](../../../../14%20Studio%20Production/Knowledge/Concepts/Choosing%20sprites%20beams%20trails%20or%20meshes.md) — Which representation fits the shape the player must perceive?
- [Beam endpoints and power paths](../../../../14%20Studio%20Production/Knowledge/Concepts/Beam%20endpoints%20and%20power%20paths.md) — Can a viewer follow the energy from its source to its destination?
- [Texel density and material responsibilities](../../../../14%20Studio%20Production/Knowledge/Concepts/Texel%20density%20and%20material%20responsibilities.md) — Why do adjacent objects look as if they belong to different games?
- [Signature motion and power shape](../../../../14%20Studio%20Production/Knowledge/Concepts/Signature%20motion%20and%20power%20shape.md) — What makes this action recognizable before the name appears?
- [Evidence levels for reference studies](../../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md) — What can this source actually support?
<!-- /knowledge:concepts -->
