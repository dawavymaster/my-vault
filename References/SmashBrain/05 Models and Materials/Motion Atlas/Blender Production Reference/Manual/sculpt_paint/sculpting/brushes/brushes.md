---
title: "Mesh Sculpt Brush Assets"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/brushes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/brushes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/brushes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Mesh Sculpt Brush Assets

Section anchor. ^rst-21cfedf359ec5b34

This is a list of all provided 'Essentials' brush assets that come with Blender.
These are based on various [Brush Types](../../brush/brush_settings.md#^rst-def1f020e9ba1642) which are mentioned for each brush..

## Add/Subtract Brushes

Section anchor. ^rst-c1e64e8e0095d1e7

These brushes generally push vertices outwards and inwards and are the most customizable to achieve a wide variety of
effects. They typically don't use a color in their thumbnail.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_brushes_overview-add-subtract.png).
**Draw**
| Brush Type: [Draw](draw.md)
| Shortcut:  **V**

The standard brush for pushing vertices inwards and outwards from the surface direction.

**Draw Sharp**
| Brush Type: [Draw Sharp](draw_sharp.md)
| Shortcut:  **Shift V**

Same as *Draw* but with a much sharper [Falloff](../../brush/falloff.md).
Useful for creating creases and sharp angles.

**Clay**
Brush Type: [Clay](clay.md)

Similar to the *Draw* brush but with a flattening effect and subtle smoothing.
Useful for polishing and building volumes.

**Clay Strips**
| Brush Type: [Clay Strips](clay_strips.md)
| Shortcut:  **C**

The same as the *Clay* brush, but more aggressive with a square falloff.
A common standard for building rough volumes.

**Clay Thumb**
| Brush Type: [Clay Thumb](clay_thumb.md)

The same as the *Clay* brush, but specifically for emulating the effect of running your thumb over surfaces.
Pushes geometry in and sideways.

**Layer**
Brush Type: [Layer](layer.md)

Draw with a fixed height. Useful for adding flat layers to a surface.

**Inflate/Deflate**
| Brush Type: [Inflate](inflate.md)
| Shortcut:  **I**

Moves the mesh in multiple direction. Useful for inflating or shrinking surfaces and volumes.

**Blob**
Brush Type: [Blob](blob.md)

Magnifies the mesh as you draw. Useful for an additional inflation effect on the stroke.

**Crease Polish**
| Brush Type: [Crease](crease.md)
| Shortcut:  **Shift C**

A Draw brush with a pinching effect. Useful for polishing existing creases or carefully creating new ones.

**Crease Sharp**
Brush Type: [Crease](crease.md)

Much sharper and stronger Crease brush. Great for creating thin and deep pinches.

## Contrast Brushes

Section anchor. ^rst-62011497ba7c9e6d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_brushes_overview-contrast.png).
Recognizable by their red thumbnail and cursor.
These brushes generally flatten or heighten the contrast of the surface.

**Smooth**
| Brush Type: [Smooth](smooth.md)
| Shortcut:  **S**

Smooths out irregularities in the surface and shrinks volumes by averaging the vertices positions.
An essential brush that is frequently used.

**Flatten/Contrast**
Brush Type: [Plane](plane.md)

Pushes vertices to an average height to create a flat surfaces. Alternatively pushes them away from the center for
more contrast.

**Plateau**
Brush Type: [Plane](plane.md)

Similar to Flatten but with a locked orientation and depth to create a consistently flat surface.

**Fill/Deepen**
Brush Type: [Plane](plane.md)

Pushes surfaces upwards towards a flat plane. Useful for filling in holes and crevices. Alternatively deepens
existing holes when holding 'Ctrl'.

**Scrape/Fill**
| Brush Type: [Plane](plane.md)
| Shortcut:  **Shift T**

Pushes surfaces inwards. Alternatively fills surfaces while holding 'Ctrl'. This is the most common brush for
flattening meshes.

**Trim**
Brush Type: [Plane](plane.md)

Pushes surfaces inwards toward a locked direction. The depth can be defined by going deeper towards surfaces along
the stroke.

**Scrape Multiplane**
Brush Type: [Scrape Multiplane](multiplane_scrape.md)

Scrapes the mesh with two angled planes at the same time, producing a sharp edge between them.

## Transform Brushes

Section anchor. ^rst-ccf0e903252d04d3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_brushes_overview-transform.png).
Recognizable by their yellow icon and cursor.
These brushes generally move, pinch and magnify the mesh.

**Pinch/Magnify**
| Brush Type: [Pinch](pinch.md)
| Shortcut:  **P**

Pulls vertices towards the center of the brush. Useful for polishing angles and creases. Alternatively pushes them
away from the center.

**Grab**
| Brush Type: [Grab](grab.md)
| Shortcut:  **G**

Moves vertices along with the mouse. An essential brush for building shapes and adjusting proportions.

**Grab 2D**
Brush Type: [Grab](grab.md)

Similar to Grab but with an infinitely projected falloff. Useful for grabbing broader shapes and giving a similar
feel to using Liquify tools in image painting applications.

**Grab Silhouette**
Brush Type: [Grab](grab.md)

Similar to Grab but only affects vertices with the normal facing sideways away from the view. Very useful for
adjusting outer silhouettes of thin objects.

**Elastic Grab**
Brush Type: [Elastic Deform](elastic_deform.md)

Used to simulate realistic deformations from grabbing of [Elastic](../../../glossary/index.md#^rst-01ad06d617b83d46) objects.

**Elastic Snake Hook**
Brush Type: [Snake Hook](snake_hook.md)

Similar to Elastic Grab but rotates affected geometry based on the stroke direction.

**Scene Project**
| Brush Type: [Scene Project](scene_project.md)

Projects vertices of the active object onto other visible meshes in the scene.

This provides more flexible and localized control than the
[Shrinkwrap modifier](../../../modeling/modifiers/deform/shrinkwrap.md),
making it useful for manually conforming geometry to a target surface.

**Snake Hook**
| Brush Type: [Snake Hook](snake_hook.md)
| Shortcut:  **K**

Pulls vertices along with the stroke to create long, snake-like forms. Geometry is rotated and magnified to allow
continuous pulling. Much more useful while having [Dyntopo](../introduction/adaptive.md#^rst-ae8086cd90aef38a) enabled.

**Pull**
Brush Type: [Snake Hook](snake_hook.md)

Iteratively picks up and lets go of geometry like the Snake Hook, but much softer. Useful for subtle small scale
deforming over longer strokes.

**Thumb**
Brush Type: [Thumb](thumb.md)

Same as *Grab* but moves vertices along the surface direction. Useful for preserving specific surfaces.

**Pose**
Brush Type: [Pose](pose.md)

Simulating an armature-like deformations. Useful for quick posing and transformations.

**Nudge**
Brush Type: [Nudge](nudge.md)

Similar as *Thumb* but dynamically picks up vertices like the *Snake Hook*.
Useful for nudging something along the mesh surface.

**Twist**
Brush Type: [Rotate](rotate.md)

Rotates vertices within the brush in the direction the cursor is moved.

**Relax Slide**
Brush Type: [Relax Slide](slide_relax.md)

Slides the topology of the mesh in the direction of the stroke
while preserving the geometrical shape of the mesh. Alternatively smooths the mesh on 'Shift'.
Also useful for redistributing topology where it is needed.

**Relax Pinch**
Brush Type: [Relax Slide](slide_relax.md)

Similar to the Relax Slide brush but pinches/relaxes geometry instead.

**Boundary**
Brush Type: [Boundary](boundary.md)

Transform specifically mesh boundaries with various deformations.

## Utility Brushes

Section anchor. ^rst-86146624e2bda7aa

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_brushes_overview-utilities.png).
No clear color assignment.
These brushes are general purpose brushes or specific.

**Density**
Brush Type: [Density](simplify.md)

Cleans up geometry by collapsing short edges. Specifically for use with [Dyntopo](../introduction/adaptive.md#^rst-ae8086cd90aef38a).

**Mask**
| Brush Type: [Mask](mask.md)
| Shortcut:  **M**

Paints a selection on parts of the mesh to be unaffected by other brushes.
It is possible to temporarily toggle this brush with **Alt-LMB**,
to temporarily toggle mask erasing use **Ctrl-Alt-LMB**,

**Draw Face Sets**
Brush Type: [Draw Face Sets](draw_facesets.md)

Paint new, smooth or extend existing Face Sets.

**Erase Multires Displacement**
Brush Type: [Erase Multires Displacement](multires_displacement_eraser.md)

Remove displacement information on a Multiresolution modifier.

**Smear Multires Displacement**
Brush Type: [Smear Multires Displacement](multires_displacement_smear.md)

Smear displacement information on a Multiresolution modifier.

## Painting Brushes

Section anchor. ^rst-78d90221ee517cd5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_brushes_overview-paint.png).
Recognizable by their blue thumbnails.
These brushes are used for painting color attributes within sculpt mode.

**Airbrush**
Brush Type: [Paint](paint.md)

A soft round brush that builds up over time instead of stroke distance.

**Blend Hard**
Brush Type: [Paint](paint.md)

Similar to Average brushes in other modes with a hard round falloff. Used to blend colors along the stroke.

**Blend Soft**
Brush Type: [Paint](paint.md)

Same as Blend Hard but with a soft round falloff.

**Blend Square**
Brush Type: [Paint](paint.md)

Same as Blend Hard but with a hard square falloff.

**Blur**
Brush Type: [Paint](paint.md)

Smooths painted colors; softening transitions and reducing sharp color differences.

**Paint Blend**
Brush Type: [Paint](paint.md)

A mix of a Paint and Blend brush. On low pen pressure the brush averages colors and with high pen pressure it
paints colors.

**Paint Hard**
Brush Type: [Paint](paint.md)

A simple hard round falloff.

**Paint Hard Pressure**
Brush Type: [Paint](paint.md)

A hard round falloff with pressure sensitivity for the brush size.

**Paint Soft**
Brush Type: [Paint](paint.md)

A soft round falloff with pressure sensitivity for only the strength.

**Paint Soft Pressure**
Brush Type: [Paint](paint.md)

A soft round falloff with pressure sensitivity for both size and strength.

**Paint Square**
Brush Type: [Paint](paint.md)

A hard square brush falloff.

**Sharpen**
Brush Type: [Smear](smear.md)

Pinches the colors inwards to create sharp edges or points.

**Smear**
Brush Type: [Smear](smear.md)

Smears colors along the stroke.

## Simulation Brushes

Section anchor. ^rst-6a32128e2bb55fe5

These brushes are similar to regular brushes but with an additional cloth simulation applied.
These are ideally used on a relatively low resolution, since the mesh density defines the size of cloth dynamics.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_brushes_overview-simulation.png).
**Drag Cloth**
Brush Type: [Cloth](cloth.md)

Nudges the geometry along the surface while minimally affecting the overall shape of the object.

**Push Cloth**
Brush Type: [Cloth](cloth.md)

Pushes geometry inwards or outwards.

**Grab Cloth**
Brush Type: [Cloth](cloth.md)

Grabs geometry within the brush radius firmly, while surrounding geometry is being simulated to follow.

**Grab Planar Cloth**
Brush Type: [Cloth](cloth.md)

Similar to Grab Cloth but with a line as the brush radius instead of a circle.

**Grab Random Cloth**
Brush Type: [Cloth](cloth.md)

Similar to Grab Cloth but with a noise texture applied to create more random variation.

**Inflate Cloth**
Brush Type: [Cloth](cloth.md)

Inflates the geometry outwards or inwards.

**Expand/Contract Cloth**
Brush Type: [Cloth](cloth.md)

Creates compression or stretching on geometry.

**Pinch Point Cloth**
Brush Type: [Cloth](cloth.md)

Pinches geometry to the center point of the radius, creating folds from all sides.

**Pinch Folds Cloth**
Brush Type: [Cloth](cloth.md)

Pinches only from two perpendicular sides along the stroke direction, creating parallel folds along the stroke.

**Bend/Twist Cloth**
Brush Type: [Pose](pose.md)

A pose brush that rotates geometry.

**Stretch/Move Cloth**
Brush Type: [Pose](pose.md)

A pose brush that translates and scales geometry.

**Bend Boundary Cloth**
Brush Type: [Boundary](boundary.md)

Bend only open boundaries of the mesh, folding the surrounding geometry in the process.

**Twist Boundary Cloth**
Brush Type: [Boundary](boundary.md)

Twist open boundaries of the mesh, creating twisting folds.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/brushes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/brushes.html)
