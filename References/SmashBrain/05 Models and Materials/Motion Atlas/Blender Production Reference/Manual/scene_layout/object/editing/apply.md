---
title: "Apply"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/apply.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/apply.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/apply.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Apply

Section anchor. ^rst-c532ea0105c16a54

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply**
:Shortcut:  **Ctrl-A**
These operations lets you apply several transformations to the selected objects.
The object transformation coordinates are transferred to the object data.
If the objects have hierarchical descendants, it also applies those transformations to their children.

Reference anchor: `bpy.ops.object.transform_apply`. ^rst-ea468725f30de0fb

## Transforms

Section anchor. ^rst-8b7417f7ff880e59

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Location / Rotation / Scale / Rotation & Scale**
Applying transforms resets an object's *Location*, *Rotation*, or *Scale* values
while visually keeping the object in place.
In practice, this means:

- The object's origin is moved to the global origin (for location).
- Rotation values are cleared to zero.
- Scale values are reset to 1.0.

The geometry itself is adjusted so that the object continues to appear unchanged in the 3D Viewport
and final render.

For simple cases you may not notice a difference,
but applying transforms can affect how modifiers, constraints, and parenting behave,
since they often depend on an object's transform values.

**Warning: Armature Objects**
Applying transforms to armatures is supported, but it does **not** affect pose locations,
animation curves, or constraints.
It is recommended to apply transforms before rigging and animation.

**Warning: 3D Gaussian Splat Point Cloud Objects**
Applying transforms to Point Cloud objects only affects point positions and does not modify
3D Gaussian Splat attributes for scale, rotation, and spherical harmonics.

**Important**
When applying transforms to an object that shares Object Data with other objects,
the data must first be made a [Single User](../../../files/data_blocks.md#^rst-7432b099247326f6).
Blender will prompt you to confirm this action.

### Options

Section anchor. ^rst-ac4d47c634f2f800

**Location**
Apply (set) the location of the selection.
This will make Blender consider the current location to be equivalent to 0 in each plane
i.e. the selection will not move, the current location will be considered to be the "default location".
The object origin will be set to actual (0, 0, 0) (where the colored axis lines intersect in each view).
**Rotation**
Apply (set) the rotation of the selection.
This will make Blender consider the current rotation to be equivalent to 0 degrees in each plane
i.e. the selection will not rotated, the current rotation will be considered to be the "default rotation".
**Scale**
Apply (set) the scale of the selection.
This will make Blender consider the current scale to be equivalent to 0 in each plane
i.e. the selection will not scaled, the current scale will be considered to be the "default scale".
**Rotation & Scale**
Apply (set) the rotation and scale of the selection. Do the above two applications simultaneously.
**Apply Properties**
Modify properties such as curve vertex radius, font size and bone envelope
according to the applied transformation. (Found in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel)
**Corrective Flip Normals**
Flips surface normals when applying a negative scale.
This prevents inverted shading that can occur when objects have negative scaling.

Reference anchor: `bpy.ops.object.transforms_to_deltas`. ^rst-3f2373ffc7c26fcb

## Transforms to Deltas

Section anchor. ^rst-bcdbc0af4477cd6d

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Location / Rotation / Scale to Deltas**
Converts the object's primary transforms (*Location*, *Rotation*, *Scale*) into
[Delta Transforms](../properties/transforms.md#^rst-6428498e7145b6be).
Any existing delta transforms will be added to the new values.

This allows you to "bake" the current transforms into the delta channels, while leaving the primary
transform channels free for new adjustments or keyframes.

Available options:

- **Location to Deltas** -- Converts the object's location to *Delta Location*.
- **Rotation to Deltas** -- Converts the object's rotation to *Delta Rotation*.
- **Scale to Deltas** -- Converts the object's scale to *Delta Scale*.
- **All Transforms to Deltas** -- Converts all three at once.

### Options

Section anchor. ^rst-783f3586dd7612a9

**Reset Values**
Clear primary transform values after transferring to deltas.

Clears the primary transform values after transferring them to deltas.
When enabled, the object's main *Location*, *Rotation*, and *Scale* are reset
(e.g. to 0 for location/rotation and 1 for scale), while the appearance remains unchanged
because the deltas now contain the previous values.

Reference anchor: `bpy.ops.object.anim_transforms_to_deltas`. ^rst-4b82d567bac13ddc

## Animated Transform to Deltas

Section anchor. ^rst-3911cb86f91a8fc2

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Animated Transform to Deltas**
Converts existing animation keyframes from the object's primary transforms
(*Location*, *Rotation*, *Scale*) into [Delta Transforms](../properties/transforms.md#^rst-6428498e7145b6be).

This means that the animation data is moved from the main transform channels
to the corresponding delta channels, leaving the main transforms unchanged at their current values.

Reference anchor: `bpy.ops.object.visual_transform_apply`. ^rst-d685e675c4204bd2

## Visual Transform

Section anchor. ^rst-584b15bac87e1c3b

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Visual Transform**
Apply the result of each selected object's constraints to that object's own transformation.
This will make the objects keep their location, rotation, and scale even if their
constraints are disabled or deleted.

Reference anchor: `objects-apply-visual_geometry_as_mesh`. ^rst-69236accc2425539

## Visual Geometry as Mesh

Section anchor. ^rst-660be8f1fbefd955

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Visual Geometry to Mesh**
Apply the visual state of all selected objects (modifiers, shape keys, hooks, etc.) to object data.
This is a way to freeze all object data into static meshes, as well as converts non-mesh types to mesh.

For details, see the [object-convert-to](convert.md#^rst-c6dd79acbfcca6d8) mesh.

Reference anchor: `bpy.ops.object.visual_geometry_to_objects`. ^rst-6dadbb2be4b46918

## Visual Geometry to Objects

Section anchor. ^rst-bcb859f8f553d8ca

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Visual Geometry to Objects**
Creates new objects from the evaluated geometry of the active object,
including the effects of all modifiers, constraints, and instancing.

This operator is similar to [Make Instances Real](apply.md#^rst-55e536f5631b870a),
but with several key differences:

- Instanced geometry is **not** realized. Instead, shared data is preserved between objects that use it.
- The original object is **not removed or modified**,
avoiding unintended disruptions to relationships with other objects.
- Instancing hierarchies are preserved by creating new objects
and collections that reflect the evaluated structure.

This operator is useful for extracting visible results of geometry nodes, modifiers, or instancing setups
without permanently modifying the original scene structure.

**Note**
Instance attributes (e.g. custom per-instance data) are currently **not** preserved.

Reference anchor: `bpy.ops.object.duplicates_make_real`. ^rst-55e536f5631b870a

## Make Instances Real

Section anchor. ^rst-fbbab276ba31870c

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Make Instances Real**
*Make Instances Real* creates a new object for each
[instance](../properties/instancing/index.md) generated by the selected ones,
and removes any direct instancing from those.

In the end, each instance becomes a real object.

**Warning**
This applies to both direct (from verts or faces...) and indirect (from particle system...) instancing.
In case you have tens of thousands of instances (from particles for example),
this can significantly slow down Blender, which does not always deal well with that many objects in a scene.

### Options

Section anchor. ^rst-4e36489ffceb98a0

By default, new objects will be added to the same collection as the one containing their instancer,
without keeping any hierarchy relationships. This behavior can be altered with the following options.

**Parent**
If *Keep Hierarchy* is not set, parents all the generated objects to the former instancer.

Otherwise, parents all the generated objects *which are not already parented* to their respective instancer,
or its matching new copy (this is important in case of recursive instancing, see the note below).

**Keep Hierarchy**
Preserves internal hierarchies (i.e. parent relationships) in the newly generated objects.

**Tip**
Usually, to get a new hierarchy as close as possible from the instancing one,
you'll want to enable both of these options.

**Note**
Preserving relationships in recursive instancing cases (instancers instancing other instancer objects, etc.)
is only supported to some extent currently.

Simple cases (like an empty instancing a collection containing instances of some other collections)
will usually work, but more complex cases will fail to fully reproduce the whole instancing hierarchy.

Reference anchor: `bpy.ops.object.parent_inverse_apply`. ^rst-ba731dbeb843ba83

## Parent Inverse

Section anchor. ^rst-04b90e9f45f606dc

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Apply → Parent Inverse**
Applies the object's [parent-inverse-matrix](parent.md#^rst-c0b9fb1237d52331) transform to the object data.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/apply.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/apply.html)
