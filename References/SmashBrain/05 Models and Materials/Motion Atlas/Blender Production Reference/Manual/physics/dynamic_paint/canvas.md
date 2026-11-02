---
title: "Canvas"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/dynamic_paint/canvas.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/dynamic_paint/canvas.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/dynamic_paint/canvas.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.DynamicPaintCanvasSettings`. ^rst-7ce9fbe09a14f2b8

# Canvas

Section anchor. ^rst-ed01252e48e5ab75

**UI reference**
:Panel:     **Physics → Dynamic Paint**
:Type:      Canvas
The Canvas type makes object receive paint from Dynamic Paint brushes.

## Settings

Section anchor. ^rst-31cf5ac692c82571

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_main-panel.png).
> Figure option: :align: right
Canvas main panel.

**Paint Surface**
A [list](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) of Dynamic Paint surfaces.
These surfaces are basically layers of paint, that work independently from each other.
You can define individual settings for them and bake them separately.

**Is Active**
The checkbox toggles whether surface is active at all.
If not selected no calculations are done.

Below you can set surface type and adjust quality and timing settings.

**Format**
Each surface has a certain format and type.
Format determines how data is stored and outputted.

**:Vertex:**
Dynamic Paint operates directly on mesh vertex data.
Results are stored by point cache and can be displayed in viewports.
However, using vertex level also requires a highly subdivided mesh to work.
**:Image Sequences:**
Dynamic Paint generates UV wrapped image files of defined resolution as output.

**Resolution**
You can adjust the output image dimensions for the *Image Sequences* surface type.
For example using 256 will lead to 256×256 image output.
Doubling the resolution will likely quadruple the baking time and vice versa.
**Anti-Aliasing**
[Anti-Aliasing](../../glossary/index.md#^rst-405bd1c1aae40c90) to smooth paint edges using a 5× multisampling method.

**Frame Start, End**
Defines surface processing start and end frame.

**Sub-Steps**
Extra samples between frames. They are usually required when there is a very fast brush.

## Surface

Section anchor. ^rst-7caffbd44317e736

**UI reference**
:Type:      Canvas
:Panel:     **Physics → Dynamic Paint → Surface**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_advanced-panel.png).
Canvas advanced panel.

From *Surface* panel you can adjust surface type and related settings.

### Surface Type

Section anchor. ^rst-d8b4571ca63be4ae

Each surface has a "type" that defines what surface is used for.

#### Paint

Section anchor. ^rst-965f9605c4740275

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_surface-type-paint.jpg).
> Figure option: :width: 320px
Paint Surface.

Paint is the basic surface type that outputs color and wetness values.
In case of vertex surfaces, results are outputted as Color Attributes.

A wetmap is a black-and-white output that visualizes paint wetness. White being maximum wetness,
black being completely dry. It is usually used as mask for rendering.
Some "paint effects" affect wet paint only.

**Dry**
Completely disable drying is useful for indefinitely spreading paint.

**Color Dry**
It can be used to define wetness level when paint colors start to shift to surface "background".
Lower values can be useful to prevent spreading paint from becoming transparent as it dries,
while higher values give better results in general.

#### Displace

Section anchor. ^rst-e17544dc514410b1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_surface-type-displace.jpg).
> Figure option: :width: 320px
Displace Surface.

This type of surface outputs intersection depth from brush objects.

**Incremental**
A new displace is added cumulatively on top of an existing displace.
**Max Displace**
The maximum level of intersection depth, larger values will be clamped to this value.
**Displace Factor**
The multiplier for the intersection depth.
You can use it to adjust final displace strength or use negative values to paint bumps.

**Tip**
If the displace output seems too rough it usually helps to add
a Smooth Modifier after Dynamic Paint in the modifier stack.

#### Waves

Section anchor. ^rst-a9cfab29d48cb0b7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_surface-type-waves.jpg).
> Figure option: :width: 320px
Waves Surface.

This surface type produces simulated wave motion. Like displace,
wave surface also uses brush intersection depth to define brush strength.

**Open Borders**
Allows waves to pass through mesh "edges" instead of reflecting from them.
**Timescale**
Directly adjusts simulation speed without affecting simulation outcome.
Lower values make simulation go slower and otherwise.
**Speed**
Affects how fast waves travel on the surface.
This setting is also corresponds to the size of the simulation.
Half the speed equals surface double as large.
**Damping**
Reduces the wave strength over time. Basically adjusts how fast wave disappears.
**Spring**
Adjusts the force that pulls water back to "zero level".
**Smoothness**
Limits the maximum steepness of the wave slope between simulation points.
This greatly helps getting rid of the "noise" that occurs
when using objects with sharp edges (like cubes) as a brush.
The default value should be enough to only get rid of the sharpest spikes,
in order to get even smoother waves use higher values at the expense of reduced detail.

**Tip**
In some cases the wave motion gets very unstable around brush.
It usually helps to reduce wave speed, brush "wave factor" or even the resolution of mesh/surface.

#### Weight

Section anchor. ^rst-6b7f1aea793b5d2d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_surface-type-weight.jpg).
> Figure option: :width: 320px
Weight Surface.

This is a special surface type only available for vertex format.
It outputs vertex weight groups that can be used by other Blender modifiers and tools.

**Tip**
It is usually preferred to use "proximity" based brushes for
weight surfaces to allow smooth falloff between weight values.

### Common Options

Section anchor. ^rst-5387a01b707b9448

For each surface type there are special settings to adjust.
Most types have the settings *Dissolve* and *Brush*:

**Dissolve**
Used to make the surface smoothly return to its original state during a defined *Time* period.
**Brush Collection**
Used to define a specific collection to pick brush objects from.
**Influence Scale, Radius Scale**
For tweaking brush settings individually for each surface.

## Cache

Section anchor. ^rst-1d4370d5f69e5af2

**UI reference**
:Type:      Canvas
:Panel:     **Physics → Dynamic Paint → Cache**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_cache-panel.png).
Canvas cache panel.

This panel is currently only visible for *Vertex* format surfaces.
You can use it to adjust and bake point cache.

## Effects

Section anchor. ^rst-4ec412659ec3d535

**UI reference**
:Type:      Canvas
:Panel:     **Physics → Dynamic Paint → Effects**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_effects-panel.png).
Effects panel.

This is a special feature for "Paint" type surface.
It generates animated movement on canvas surface.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/dynamic_paint/canvas.rst#L227).

**Effects**
**Spread**
Paint slowly spreads to surrounding points eventually filling all connected areas.
**Drip**
Paint moves in specific direction specified by Blender force fields,
gravity and velocity with user-defined influences.
**Shrink**
Painted area slowly shrinks until it disappears completely.

For spread and drip effects, only "wet paint" is affected, so as the paint dries,
movement becomes slower until it stops.

## Initial Color

Section anchor. ^rst-b3ab18f48ad084e3

**UI reference**
:Type:      Canvas
:Panel:     **Physics → Dynamic Paint → Initial Color**
Allows you to define the initial color of the canvas. (Todo 2.62)

- None
- Color
- UV Texture
- Vertex Color

## Output

Section anchor. ^rst-91673422b42c246f

**UI reference**
:Type:      Canvas
:Panel:     **Physics → Dynamic Paint → Output**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_dynamic-paint_canvas_output-panel.png).
Canvas Output panel.

From Output panel you can adjust how surface outputs its results.

### Vertex

Section anchor. ^rst-cd7c8f4ec3a82b2b

For *Vertex* format surfaces, you can select a mesh data layer
(color/weight depending on surface type) to generate results to.
You can use the "+"/"-" icons to add/remove a data layers of given name.
If layer with given name is not found, it is shown as red.

### Image Sequence

Section anchor. ^rst-e5b3740caff98f84

For *Image Sequence* surfaces,
you can define used UV maps and output file saving directory, filenames and image format.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/dynamic_paint/canvas.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/dynamic_paint/canvas.html)
