---
title: "Brush"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/dynamic_paint/brush.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/dynamic_paint/brush.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/dynamic_paint/brush.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.DynamicPaintBrushSettings`. ^rst-db18aa195f146afe

# Brush

Section anchor. ^rst-402b7035810a539b

**UI reference**
:Panel:     **Physics → Dynamic Paint**
:Type:      Brush
The Brush type makes object apply paint on the canvas.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_main-panel.png).
Brush main panel.

From the first brush panel you can define how brush affects canvas color surfaces.

**Paint Color**
Color of the paint.
**Alpha**
Defines brush alpha or visibility. Final wetness is also affected by alpha.
**Wetness**
Defines how "wet" new paint is. Wetness is visible on "Paint" surface "wetmap".
Speed of "Drip" and "Spread" effects also depends on how wet the paint is.
**Absolute Alpha**
This setting limits brush alpha influence.
Without it, brush is "added" on surface over and over again each frame,
increasing alpha and therefore influence of brush on canvas. In many cases however,
it is preferred to not increase brush alpha if it already is on brushes level.
**Erase Paint**
Makes brush dissolve existing paint instead of adding it.

## Source

Section anchor. ^rst-c6c93d36f44f5e9a

**UI reference**
:Type:      Brush
:Panel:     **Physics → Dynamic Paint → Source**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-panel.png).
Paint source panel.

*Paint* source setting lets you define how brush influence/intersection is defined.

### Mesh Volume
The Brush affects all surface point inside the mesh volume.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-mesh-volume.png).
Source: Mesh Volume.

### Proximity
Only uses defined distance to the closest point on brush mesh surface.
Note that inside of the volume is not necessarily affected because it is not close to the surface.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-proximity.png).
Source: Proximity. Brush affects all canvas pixels around it.

### Mesh Volume + Proximity
Same as volume type, but also has influence over defined distance.

**Inner Proximity**
Applies proximity inside the mesh volume.
**Negate Volume**
Negates brush alpha within mesh volume.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-mesh-volume-proximity-1.png).
The Volume + Proximity brush with no additional settings.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-mesh-volume-proximity-2.png).
Inner Proximity. Proximity falloff is now visible inside the volume.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-mesh-volume-proximity-3.png).
Negate Volume. Inner side of the volume has become completely transparent.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-mesh-volume-proximity-4.png).
Inner Proximity and Negate Volume enabled together.

### Object Center
Instead of calculating proximity to the brush object mesh, which can be quite slow in some cases,
only the distance to the center is calculated. This is much faster and often good enough.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-object-center.png).
Source: Object Center.

### Particle System
Brush influence is defined by particles from a selected particle system.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_solid-smooth-radius.png).
> Figure option: :align: right
**Effect Solid Radius**
Defines the distance, inside which paint is solid color.

**Use Particle Radius**
Uses the settings in the particle panel to determine solid radius size.
Solid Radius size disabled while Particle Radius enabled.

**Smooth Radius**
An additional radius outside Solid Radius to add a smooth falloff.

If you set "Smooth Radius" to zero, particle will be painted as a solid sphere.
If you set "Solid Radius" to zero, it gets painted as a smooth halo.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_solid-smooth-radius-values.jpg).
> Figure option: :align: center
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-particle-system.png).
Source: Particle System.

### Common Options

Section anchor. ^rst-62c9bb0175773de2

**Paint Distance**
The maximum distance to mesh surface to affect paint.

**Project**
Projects brush to the canvas from a defined direction.
Basically this can be considered as "direction aligned" proximity.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_source-project.png).
The Project option enabled. See how brush only affects canvas in normal direction.

**Falloff**
**:Sharp:**
Paints solid paint within the defined distance.
**:Smooth:**
Makes paint to linearly fade out until becoming completely invisible
when it reaches the maximum distance.
**:Color Ramp:**
Allows you to manually make a custom falloff behavior.

## Velocity

Section anchor. ^rst-4643b2d44d1c0e57

**UI reference**
:Type:      Brush
:Panel:     **Physics → Dynamic Paint → Velocity**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_velocity-panel.png).
Velocity panel.

This panel shows brush options that are based on object velocity.

On top you have a color ramp and several related settings.
Basically the color ramp represents brush velocity values:
left side being zero velocity and right side being the "Max velocity".
Speed is measured in "units per frame".

Checkboxes above can be used to define color ramp influence.

**Multiply Alpha**
Uses color ramp's alpha value depending on current velocity and multiplies brush alpha with it.
**Replace Color**
Replaces the brush color with the values from the [ui-color-ramp-widget](../../interface/controls/templates/color_ramp.md#^rst-7c2fd7f7cca8870d).
**Multiply Depth**
Multiplies brushes "depth intersection" effect.
Basically you can adjust displace and wave strength depending on brush speed.
**Do Smudge**
Enabling Smudge makes the brush "smudge" (or "smear") existing colors on the surface as it moves.
The strength of this effect can be defined from the *Smudge Strength* property.

Even when smudge is enabled brush still does its normal paint effect.
If you want a purely smudging brush use zero alpha.
It is also possible to have *Erase* option enabled together with smudge.

## Waves

Section anchor. ^rst-9e0340b052ae8576

**UI reference**
:Type:      Brush
:Panel:     **Physics → Dynamic Paint → Waves**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_brush_waves-panel.png).
Brush Waves panel.

This panel is used to adjust brush influence to "Wave" surfaces.

Reference anchor: `bpy.types.DynamicPaintBrushSettings.wave_type`. ^rst-214599a7778ed7c9

**Wave Type**
Select what effect the brush creates in the wave simulation.

**:Depth Change:**
The brush creates waves when the intersection depth with the surface is *changed* on that point.
If the brush is not moved, it will have no effect.

Using a negative "Factor" with this type can create a nice looking "wake" for moving objects like ships.
**:Obstacle:**
Constantly affects surface whenever intersecting.
Waves are also reflected off this brush type.
However, due to the nature of wave simulation algorithm this type creates
an unnatural "dent" in the surface if the brush is not moved.
**:Force:**
Directly affects the velocity of wave motion.
Therefore the effect is not one-to-one with brush intersection depth, yet the force strength depends on it.
**:Reflect Only:**
This type has no visible effect on the surface alone but reflects waves that are already on the surface.

Reference anchor: `bpy.types.DynamicPaintBrushSettings.wave_factor`. ^rst-220420bf26306128

**Factor**
Adjusts how strongly brush "depth" affects the simulation.
You can also use negative values to make brush pull water up instead of down.

Reference anchor: `bpy.types.DynamicPaintBrushSettings.wave_clamp`. ^rst-58ef8ed1a98671c4

**Clamp Waves**
In some cases the brush goes very deep inside the surface messing whole simulation up.
You can use this setting to "limit" influence to only certain depth.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/dynamic_paint/brush.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/dynamic_paint/brush.html)
