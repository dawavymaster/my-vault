---
title: "Dyntopo"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tool_settings/dyntopo.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/dyntopo.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/dyntopo.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.sculpt.dynamic_topology_toggle`. ^rst-425ea7cff6efebd9

# Dyntopo

Section anchor. ^rst-3fdb8cfc8d0a3729

**UI reference**
:Mode:      Sculpt Mode
:Panel:     **Sidebar → Tool → Dyntopo**
Dynamic Topology (aka Dyntopo) can be toggled with the checkbox.
With dynamic topology active, most brushes will subdivide the mesh during the stroke.

For a general explanation of dynamic topology, visit
the [Introduction](../introduction/adaptive.md).

Reference anchor: `bpy.types.Sculpt.detail_size`. ^rst-368106cfa36576fc

Reference anchor: `bpy.types.Sculpt.constant_detail_resolution`. ^rst-dba4f0b7052e0353

Reference anchor: `bpy.types.Sculpt.detail_percent`. ^rst-6345043c86cc9ce4

Reference anchor: `bpy.ops.sculpt.dyntopo_detail_size_edit`. ^rst-c987c7cbc8e97b83

**Detail Size/Percentage, Resolution **R****
Each Detail Type's detail is set here. Depending on the Detail Type being used
this property will rather show as a pixel count (px), or percentage.

**R** allows you to interactively set the detail, with a preview of the detail's density in the 3D Viewport.

**[icon omitted: eyedropper] Sample Detail Size**
When using *Constant Detail*, it is possible to sample the detail value of a certain mesh area
by clicking the pipette icon next to the detail setting and then clicking on the area.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/dyntopo.rst#L33).

Reference anchor: `bpy.types.Sculpt.detail_refine_method`. ^rst-6a653b61210e86da

**Refine Method**
Setting the option will determine which of the methods will be used when altering the topology.

**:Subdivide Edges:**
Just like the Subdivide tool, this method will only subdivide topology
to match the detail given.
**:Collapse Edges:**
When topology is too dense, and is smaller than the detail given, edges will
be collapsed to fit the detail size appropriately.
**:Subdivide Collapse:**
This method combines the two methods, subdividing edges smaller than
the detail size, and collapsing topology.

Reference anchor: `bpy.types.Sculpt.detail_type_method`. ^rst-964c9b379c26ef27

**Detailing**
Dyntopo uses the following different detail methods to create dynamic detail on an object.

**:Relative Detail:**
This method uses a detail size based on the number of pixels, and in turn
will create topology in that size. Zoom out big details, zoom in small fine details.
**:Constant Detail:**
To keep detail uniform across the entire object, Constant Detail can be used.
The detail is a divisor of a Blender unit - higher values mean finer details.
**:Brush Detail:**
Giving more control over the topology, with this method you can create topology
based on the brush size. You can increase and lower topology by resizing the brush itself.
The detail size is based the size of the brush itself,
where full detail will create topology the size of the brush radius itself.
**:Manual Detail:**
Similar to constant detail, this value sets a percentage value uniform across the object, but only
applies detailing changes when using Flood Fill.

Reference anchor: `bpy.ops.sculpt.detail_flood_fill`. ^rst-bf6d62e018430fc3

**Detail Flood Fill **Ctrl-R****
When using *Constant* or *Manual* *Detailing*, this option is made available,
allowing you to fill the entire object with a uniform detail, based on the resolution.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/dyntopo.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tool_settings/dyntopo.html)
