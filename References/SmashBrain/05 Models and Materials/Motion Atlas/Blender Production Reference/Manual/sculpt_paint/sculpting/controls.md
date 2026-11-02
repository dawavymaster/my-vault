---
title: "Controls"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/controls.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/controls.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/controls.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Controls

Section anchor. ^rst-3aa1bac94c4b9d9c

## Auto-Masking

Section anchor. ^rst-e1e2a81020a2ee8d

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Header → Auto-Masking**
:Shortcut:     **Alt-A**
These properties automatically mask geometry based on geometric features of the mesh.
It's an quick alternative to frequent manual masking.
These masks are initialized on every new stroke or tool usage. They are also never visible as an overlay.

Note, these properties are applied across all sculpt brushes, however, they can also be configured
per brush in the [Advanced Brush Settings](../brush/brush_settings.md#^rst-31bebe4473bf7f9f).

These properties can be accessed via a [bpy.types.UIPieMenu](../../interface/controls/buttons/menus.md#^rst-95d4c7eb5621a67b) by pressing **Alt-A**.

All auto-masking modes can be combined, which makes the generated auto-mask more specific.
For example it's possible to auto-mask a specific face set,
while excluding disconnected topology and face set boundaries,
and only affect faces that are oriented towards the view via View Normal.

Reference anchor: `bpy.types.Sculpt.use_automasking_topology`. ^rst-c051013ef977000c

**Topology**
Only vertices that are topologically connected to where you started
the stroke/tool on are affected. So loose geometry islands will be auto-masked.

Additionally for the [Grab](brushes/grab.md) and
[Thumb](brushes/thumb.md) brushes, anything that
is not connected within the brush radius will be auto-masked.
So even if geometry is connected somewhere,
it is considered separate if the connection is not within the radius.

Reference anchor: `bpy.types.Sculpt.use_automasking_face_sets`. ^rst-dee67a88189324e0

**Face Sets**
Only vertices that are part of the same face set that you started the stroke/tool on are affected.

**Tip**
If no topology or face set is visible under the cursor at the start of the stroke,
the previously auto-masked area will be targeted.
This is especially useful with the "Projected" falloff shape in the
[Falloff Settings](../brush/falloff.md).

Reference anchor: `bpy.types.Sculpt.use_automasking_boundary_edges`. ^rst-5138bb3dea914016

**Mesh Boundary**
Vertices that are part of open boundary edges are not affected.
This also includes boundary edges to hidden faces.

**Propagation Steps**
Increases the soft gradient towards the auto-masked boundary edges.
Each step iterates the distance one edge further.
This setting is used for both Mesh Boundary and Face Sets Boundary.

**Create Mask**
This will execute the [sculpt-mask_from_mesh_boundary](editing/mask.md#^rst-20d1944d646d658c) operator with the current auto-masking
settings. This is very useful to visualize the current auto-mask, or to edit the mask further manually.

Reference anchor: `bpy.types.Sculpt.use_automasking_boundary_face_sets`. ^rst-af0e08369c5e97f9

**Face Sets Boundary**
Vertices that are part of a boundary between face sets are not affected.
This also includes boundary edges to hidden faces.
Propagation Steps are shared with Mesh Boundary auto-masking.

**Create Mask**
This will execute the [bpy.ops.sculpt.mask_from_boundary](editing/mask.md#^rst-ce98ece933e1f1d3) operator with the current auto-masking
settings. This is very useful to visualize the current auto-mask, or to edit the mask further manually.

Reference anchor: `bpy.types.Sculpt.use_automasking_cavity`. ^rst-aa73fbda0d44628c

**Cavity**
Vertices that are the peaks of the surface curvature are not affected.
While this auto-mask is primarily meant for painting,
it can also be used for regular sculpting.

**Factor**
The overall contrast of how strong the cavity is applied. The value of 0.5 is the default,
but better results can also be achieved on 0.2 if a Custom Curve is used as well.

**Blur**
The number of times the cavity mask is blurred. A value of 0 will give the pure cavity auto-mask.
Anything higher than 6 will likely have a less visible effect and decrease performance.
Even though the value is capped to 10, it can be increased up to 25 if typing in the value.

**Custom Curve**
Use a custom curve to fine tweak the cavity auto-mask.
This is very useful if only small crevices or flat surfaces should be affected.
Or for example if the contrast should be increased/decreased in a specific way.
**Create Mask**
This will execute the [bpy.ops.sculpt.mask_from_cavity](editing/mask.md#^rst-2c6b0e1a46535e5a) operator with the current auto-masking settings.
This is very useful to visualize the current auto-mask, or to edit the mask further manually.

Reference anchor: `bpy.types.Sculpt.use_automasking_cavity_inverted`. ^rst-6e50df54b2e1ef85

**Cavity (Inverted)**
This is the same as "Cavity", but inverted.
This means the valleys/crevices of the surface curvature will not be affected.
It cannot be used at the same time as Cavity and shares all of its settings.
Enable this to quickly invert the cavity auto-mask.

Reference anchor: `bpy.types.Sculpt.use_automasking_view_normal`. ^rst-9eb359f0b0941d64

**View Normal**
Only vertices with a [Normal](../../glossary/index.md#^rst-26d54bb961ac832a) that face the viewer are affected.
This is similar to the "Front Faces Only" toggle in the
[Brush Setting](tool_settings/brush_settings.md), to only affect visible geometry.
The advantage of this auto-mask is that it has more options and works on sculpt mode as a whole.

**Occlusion**
Change the View Normal behavior to only affect vertices that are not occluded by other faces.
This setting is incompatible with the other Limit and Falloff sliders.
It also causes a much slower performance.

**Limit**
Determines the range of angles that will be affected. 90 degrees encompasses all that is visible.

**Falloff**
Extends the angular range of the Limit slider with a soft falloff gradient.
This falloff will visually extend the limit range further.

Reference anchor: `bpy.types.Sculpt.automasking_start_normal_falloff`. ^rst-8ed227de4ef102b6

Reference anchor: `bpy.types.Sculpt.automasking_start_normal_limit`. ^rst-4f55bd584135a6df

Reference anchor: `bpy.types.Sculpt.use_automasking_start_normal`. ^rst-87a082052ab5b560

**Area Normal**
Very similar to the View Normal, but uses the Normal of the surface that you started the stroke/tool on.
This way any direction can be chosen for what vertices will be affected.
It has the same Limit and Falloff sliders as the View Normal auto-mask.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/controls.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/controls.html)
