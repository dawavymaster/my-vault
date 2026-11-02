---
title: Effects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: effects/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Effects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

You can create special effects by parenting special effect objects to other
objects or attachments.

## Light sources

Light sources let you attach lighting effects to objects or attachments. There
are three types of light sources:

- A [PointLight](../reference/engine/classes/PointLight.md)
  emits light spherically from a single point. This object is ideal for
  non-directional lights like bulbs, torches, and fireballs.
- A [SpotLight](../reference/engine/classes/SpotLight.md)
  emits light in the shape of a cone with a spherical base. This object is ideal
  for directional lights like street lamps, flashlights, and headlights.
- A [SurfaceLight](../reference/engine/classes/SurfaceLight.md) emits light from the face of a BasePart. This object is
  ideal for lighting from TV or computer screens, billboards, and fluorescent
  panels.

<GridContainer numColumns="3">
  

    [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/PointLight-Range-8.jpg)
    
Point lights

  

  

    [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SpotLight-Face-Bottom.jpg)
    
Spotlights

  

  

    [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/light-sources/SurfaceLight-Angle-0.jpg)
    
Surface lights

  

</GridContainer>

## Particle emitters

A [particle emitter](particle-emitters.md) is an object that emits customizable 2D images (particles) into the world, useful for simulating special effects like fire, smoke, and sparks.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/particle-emitter/Showcase.mp4)


## Beams

A [beam](beams.md) is an object that renders a texture between two
[Attachment](../reference/engine/classes/Attachment.md) objects [Beam.Attachment0](../reference/engine/classes/Beam.md) and
[Beam.Attachment1](../reference/engine/classes/Beam.md). By setting beam properties, you can:

- Add a [texture](beams.md#texture) and [color gradient](beams.md#color) to create interesting visuals like waterfalls and force fields.
- Modify a beam's [transparency](beams.md#transparency) so that it fades over time.
- Warp its shape by changing the [width](beams.md#width) or [curve](beams.md#curve) of each attachment point.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Showcase.mp4)


## Trails

A [trail](trails.md) is an object that creates a trail between and behind two [Attachment](../reference/engine/classes/Attachment.md) objects as they move through space. Trails can help players visualize movement, such as a sword slashing through the air, projectiles flying to their target, or footprints walking away.

By setting trail properties, you can:

- Add a [texture](trails.md#texture) to create interesting visuals.
- Set a constant or gradient [color](trails.md#color).
- Modify a trail's [lifetime](trails.md#lifetime).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/trail/Showcase.mp4)


## Highlighting

[Highlight](../reference/engine/classes/Highlight.md) is a visual effect which you can use to call attention to a specific object within a game, such as to provide visual feedback that the object is important and/or interactable. See [Highlighting Objects](highlighting.md) for details.

<GridContainer numColumns="3">
  

    [Upstream media: A tree mesh against a grey background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineTransparency-1.jpg)
    
Base object

  

  

    [Upstream media: The same tree mesh with a white outline and a red highlight interior.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/Adding-Highlight.jpg)
    
White outline, 50% red interior

  

  

    [Upstream media: The same tree mesh with a yellow outline and a black highlight interior.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/Overview-Yellow-Outline.jpg)
    
Yellow outline, black interior

  

</GridContainer>

Related: [Subject index](../../Indexes/effects.md) · [Reference home](../../INDEX.md)
